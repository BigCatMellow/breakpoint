using System;
using System.Collections.Generic;
using System.Diagnostics;
using System.Drawing;
using System.Drawing.Imaging;
using System.Globalization;
using System.IO;
using System.Runtime.InteropServices;
using System.Web.Script.Serialization;
using System.Windows.Forms;

internal sealed class Viewport
{
    public const int SampleCount = 16;
    public const int ChannelTolerance = 10;
    private const int ReadoutWidth = 260;
    private const int ReadoutHeight = 34;
    public readonly Size ClientSize;
    public readonly Rectangle Map;
    public readonly int[][] Samples;
    public readonly double[] Transform;
    private const string ToolkitMapId = "AUROA-HD-99cd5b07be5c";
    private readonly bool toolkitGrid;

    private Viewport(Size clientSize, Rectangle map, int[][] samples, double[] transform, bool toolkitGrid)
    {
        ClientSize = clientSize;
        Map = map;
        Samples = samples;
        Transform = transform;
        this.toolkitGrid = toolkitGrid;
    }

    private static void ValidateMap(Size client, Rectangle map)
    {
        if (client.Width < 640 || client.Height < 480 || client.Width > 8192 || client.Height > 8192
            || map.Width < 128 || map.Height < 128 || map.X < 0 || map.Y < 0
            || (long)map.X + map.Width > client.Width || (long)map.Y + map.Height > client.Height)
            throw new ArgumentException("The map rectangle must fit within the unscaled game client.");
        Rectangle readout = ReadoutBounds(client);
        for (int i = 0; i < SampleCount; i++)
            if (readout.Contains(SamplePoint(map, i)))
                throw new ArgumentException("A fingerprint point overlaps the top-right readout. Choose a slightly different rectangle.");
    }

    public static Rectangle ReadoutBounds(Size client)
    {
        return new Rectangle(client.Width - ReadoutWidth - 16, 16, ReadoutWidth, ReadoutHeight);
    }

    public static Viewport Read(string path)
    {
        var config = new JavaScriptSerializer().DeserializeObject(File.ReadAllText(path)) as Dictionary<string, object>;
        if (config == null) throw new ArgumentException("Expected a JSON object for the overlay profile.");
        if (Integer(config["schema"]) != 1) throw new ArgumentException("Unsupported overlay profile schema.");
        var client = new Size(Integer(config["width"]), Integer(config["height"]));
        var mapBounds = (object[])config["map"];
        if (mapBounds.Length != 4) throw new ArgumentException("Expected four map bounds.");
        var map = new Rectangle(Integer(mapBounds[0]), Integer(mapBounds[1]), Integer(mapBounds[2]), Integer(mapBounds[3]));
        ValidateMap(client, map);
        var sourceSamples = (object[])config["samples"];
        if (sourceSamples.Length != SampleCount) throw new ArgumentException("Expected 16 map samples.");
        var samples = new int[SampleCount][];
        for (int i = 0; i < samples.Length; i++)
        {
            var row = (object[])sourceSamples[i];
            if (row.Length != 5) throw new ArgumentException("Each map sample requires a point and RGB channels.");
            samples[i] = Array.ConvertAll(row, Integer);
            Point expected = SamplePoint(map, i);
            Point actual = new Point(samples[i][0], samples[i][1]);
            if (actual != expected)
                throw new ArgumentException("The samples must use the generated map grid.");
            for (int channel = 2; channel < 5; channel++)
                if (samples[i][channel] < 0 || samples[i][channel] > 255)
                    throw new ArgumentException("Invalid RGB value.");
        }
        ValidateContrast(samples);
        var transform = Array.ConvertAll((object[])config["transform"], Number);
        if (transform.Length != 6 || Math.Abs(transform[0] * transform[4] - transform[1] * transform[3]) < 1e-15)
            throw new ArgumentException("Expected a nondegenerate six-coefficient transform.");
        object mapId;
        bool toolkitGrid = config.TryGetValue("map_id", out mapId);
        if (toolkitGrid && !ToolkitMapId.Equals(mapId))
            throw new ArgumentException("Unsupported Toolkit map revision.");
        return new Viewport(client, map, samples, transform, toolkitGrid);
    }

    private static int Integer(object value)
    {
        if (!(value is int)) throw new ArgumentException("Expected an integer.");
        return (int)value;
    }

    private static double Number(object value)
    {
        if (!(value is int || value is long || value is decimal || value is double))
            throw new ArgumentException("Expected a number.");
        double result = Convert.ToDouble(value, CultureInfo.InvariantCulture);
        if (double.IsNaN(result) || double.IsInfinity(result))
            throw new ArgumentException("Expected a finite number.");
        return result;
    }

    private static Point SamplePoint(Rectangle map, int index)
    {
        return new Point(map.X + (2 * (index % 4) + 1) * map.Width / 8,
                         map.Y + (2 * (index / 4) + 1) * map.Height / 8);
    }

    private static void ValidateContrast(int[][] samples)
    {
        var colors = new HashSet<int>();
        foreach (var sample in samples)
            colors.Add(((sample[2] / 32) << 6) | ((sample[3] / 32) << 3) | (sample[4] / 32));
        if (colors.Count < 4)
            throw new ArgumentException("Pick a map rectangle with more color variation.");
    }

    public static string Fingerprint(Bitmap image, Rectangle map)
    {
        ValidateMap(image.Size, map);
        var samples = new int[SampleCount][];
        for (int i = 0; i < samples.Length; i++)
        {
            Point point = SamplePoint(map, i);
            Color color = image.GetPixel(point.X, point.Y);
            samples[i] = new[] { point.X, point.Y, (int)color.R, (int)color.G, (int)color.B };
        }
        ValidateContrast(samples);
        return new JavaScriptSerializer().Serialize(new {
            schema = 1, width = image.Width, height = image.Height,
            map = new[] { map.X, map.Y, map.Width, map.Height }, samples = samples
        });
    }

    public bool Matches(Bitmap image)
    {
        foreach (var sample in Samples)
        {
            Color actual = image.GetPixel(sample[0] - Map.X, sample[1] - Map.Y);
            if (Math.Abs(actual.R - sample[2]) > ChannelTolerance
                || Math.Abs(actual.G - sample[3]) > ChannelTolerance
                || Math.Abs(actual.B - sample[4]) > ChannelTolerance) return false;
        }
        return true;
    }

    public string Readout(Point pixel)
    {
        double easting = Transform[0] * pixel.X + Transform[1] * pixel.Y + Transform[2];
        double northing = Transform[3] * pixel.X + Transform[4] * pixel.Y + Transform[5];
        if (toolkitGrid)
            return String.Format(CultureInfo.InvariantCulture, "~ X {0:0.000}  Y {1:0.000}", easting, northing);
        return String.Format(CultureInfo.InvariantCulture, "E {0:0} m    N {1:0} m", easting, northing);
    }
}

internal sealed class Overlay : Form
{
    [StructLayout(LayoutKind.Sequential)]
    private struct NativeRect { public int Left, Top, Right, Bottom; }

    [StructLayout(LayoutKind.Sequential)]
    private struct NativePoint { public int X, Y; }

    [DllImport("user32.dll")] private static extern IntPtr GetForegroundWindow();
    [DllImport("user32.dll")] private static extern uint GetWindowThreadProcessId(IntPtr window, out int processId);
    [DllImport("user32.dll")] private static extern bool GetClientRect(IntPtr window, out NativeRect rect);
    [DllImport("user32.dll")] private static extern bool ClientToScreen(IntPtr window, ref NativePoint point);
    [DllImport("user32.dll")] private static extern bool RegisterHotKey(IntPtr window, int id, uint modifiers, uint key);
    [DllImport("user32.dll")] private static extern bool UnregisterHotKey(IntPtr window, int id);

    private readonly Viewport view;
    private readonly Label readout = new Label();
    private readonly Timer timer = new Timer();
    private readonly Bitmap capture;
    private readonly Graphics capturer;
    private bool closeKeyRegistered;
    private IntPtr previousWindow;
    private bool previousSampleMatches;
    private string status;

    protected override bool ShowWithoutActivation { get { return true; } }

    protected override CreateParams CreateParams
    {
        get
        {
            CreateParams parameters = base.CreateParams;
            // WS_EX_TRANSPARENT, WS_EX_TOOLWINDOW, WS_EX_NOACTIVATE.
            parameters.ExStyle |= 0x20 | 0x80 | 0x08000000;
            return parameters;
        }
    }

    public Overlay(Viewport view)
    {
        this.view = view;
        capture = new Bitmap(view.Map.Width, view.Map.Height);
        capturer = Graphics.FromImage(capture);
        FormBorderStyle = FormBorderStyle.None;
        ShowInTaskbar = false;
        StartPosition = FormStartPosition.Manual;
        TopMost = true;
        Opacity = 0.96; // Layered window so WS_EX_TRANSPARENT applies to hit-testing.
        BackColor = Color.FromArgb(24, 26, 28);
        AutoScaleMode = AutoScaleMode.None;
        ClientSize = Viewport.ReadoutBounds(view.ClientSize).Size;
        readout.Dock = DockStyle.Fill;
        readout.ForeColor = Color.White;
        readout.TextAlign = ContentAlignment.MiddleCenter;
        Controls.Add(readout);
        timer.Interval = 250;
        timer.Tick += RefreshReadout;
    }

    public void Run()
    {
        // Ctrl+Shift+F10 allows the click-through overlay to exit from the game.
        closeKeyRegistered = RegisterHotKey(Handle, 1, 0x0002 | 0x0004 | 0x4000, 0x79);
        if (!closeKeyRegistered) throw new InvalidOperationException("Could not register the overlay close key (Ctrl+Shift+F10).");
        Console.WriteLine("Overlay ready. Press Ctrl+Shift+F10 to close.");
        timer.Start();
        try { Application.Run(); }
        finally { UnregisterHotKey(Handle, 1); closeKeyRegistered = false; }
    }

    protected override void WndProc(ref Message message)
    {
        if (message.Msg == 0x0312 && closeKeyRegistered && message.WParam.ToInt32() == 1)
        {
            timer.Stop();
            Hide();
            Application.ExitThread();
        }
        else if (message.Msg == 0x0084) message.Result = new IntPtr(-1); // HTTRANSPARENT.
        else base.WndProc(ref message);
    }

    protected override void Dispose(bool disposing)
    {
        if (disposing)
        {
            timer.Dispose();
            capturer.Dispose();
            capture.Dispose();
        }
        base.Dispose(disposing);
    }

    private static bool IsGameWindow(IntPtr window)
    {
        int processId;
        if (window == IntPtr.Zero || GetWindowThreadProcessId(window, out processId) == 0) return false;
        try
        {
            using (Process process = Process.GetProcessById(processId))
                return String.Equals(process.ProcessName, "GRB", StringComparison.OrdinalIgnoreCase)
                    || String.Equals(process.ProcessName, "GRB_vulkan", StringComparison.OrdinalIgnoreCase);
        }
        catch (ArgumentException) { return false; }
        catch (InvalidOperationException) { return false; }
    }

    public static bool TryGetGameClient(out IntPtr window, out Rectangle bounds)
    {
        window = GetForegroundWindow();
        bounds = Rectangle.Empty;
        NativeRect client;
        NativePoint origin = new NativePoint();
        if (!IsGameWindow(window) || !GetClientRect(window, out client)
            || !ClientToScreen(window, ref origin)
            || client.Right <= 0 || client.Bottom <= 0) return false;
        bounds = new Rectangle(origin.X, origin.Y, client.Right, client.Bottom);
        return true;
    }

    private void RefreshReadout(object sender, EventArgs args)
    {
        IntPtr window;
        Rectangle client;
        if (!TryGetGameClient(out window, out client))
        {
            ReportStatus("Waiting for an accessible foreground Breakpoint client.");
            previousSampleMatches = false;
            Hide();
            return;
        }

        if (client.Size != view.ClientSize)
        {
            ReportStatus(String.Format("Client size {0}x{1}; expected {2}x{3}.",
                client.Width, client.Height, view.ClientSize.Width, view.ClientSize.Height));
            previousSampleMatches = false;
            Hide();
            return;
        }

        var pixel = new Point(Cursor.Position.X - client.X, Cursor.Position.Y - client.Y);
        var readoutBounds = Viewport.ReadoutBounds(view.ClientSize);
        if (!view.Map.Contains(pixel) || readoutBounds.Contains(pixel))
        {
            ReportStatus("Cursor is outside the calibrated map rectangle.");
            previousSampleMatches = false;
            Hide();
            return;
        }

        bool matches;
        string waiting = "Map pixels differ from the saved profile.";
        try
        {
            capturer.CopyFromScreen(client.X + view.Map.X, client.Y + view.Map.Y, 0, 0, view.Map.Size);
            matches = view.Matches(capture);
        }
        catch (System.ComponentModel.Win32Exception)
        {
            matches = false;
            waiting = "Windows could not capture the game client.";
        }
        if (matches && previousSampleMatches && previousWindow == window)
        {
            readout.Text = view.Readout(pixel);
            Location = new Point(client.X + readoutBounds.X, client.Y + readoutBounds.Y);
            if (!Visible) Show();
            ReportStatus("Showing Toolkit or grid coordinates.");
        }
        else
        {
            Hide();
            ReportStatus(matches ? "Checking a second map sample." : waiting);
        }
        previousWindow = window;
        previousSampleMatches = matches;
    }

    private void ReportStatus(string message)
    {
        if (status == message) return;
        status = message;
        Console.WriteLine("{0:HH:mm:ss} {1}", DateTime.Now, message);
    }
}

internal static class Program
{
    [DllImport("user32.dll")] private static extern bool SetProcessDPIAware();
    [DllImport("user32.dll")] private static extern bool SetProcessDpiAwarenessContext(IntPtr context);

    private static void EnableDisplayCoordinates()
    {
        try
        {
            if (SetProcessDpiAwarenessContext(new IntPtr(-4))) return;
        }
        catch (EntryPointNotFoundException) { }
        SetProcessDPIAware();
    }

    private static void CaptureGame(string path)
    {
        EnableDisplayCoordinates();
        Console.WriteLine("Switch to the Breakpoint tacmap. Capturing the foreground game client in five seconds.");
        System.Threading.Thread.Sleep(5000);
        IntPtr window;
        Rectangle client;
        if (!Overlay.TryGetGameClient(out window, out client))
            throw new InvalidOperationException("Breakpoint was not the foreground application. Nothing was captured.");
        using (var image = new Bitmap(client.Width, client.Height))
        using (Graphics graphics = Graphics.FromImage(image))
        {
            graphics.CopyFromScreen(client.X, client.Y, 0, 0, client.Size);
            IntPtr stillForeground;
            Rectangle currentClient;
            if (!Overlay.TryGetGameClient(out stillForeground, out currentClient)
                || stillForeground != window || currentClient != client)
                throw new InvalidOperationException("The foreground game window changed during capture. Nothing was saved.");
            using (var output = new FileStream(path, FileMode.CreateNew, FileAccess.Write))
                image.Save(output, ImageFormat.Png);
        }
    }

    [STAThread]
    private static int Main(string[] args)
    {
        try
        {
            if (args.Length == 6 && args[0] == "--fingerprint")
            {
                using (var image = new Bitmap(args[1]))
                    Console.WriteLine(Viewport.Fingerprint(image, new Rectangle(int.Parse(args[2]),
                        int.Parse(args[3]), int.Parse(args[4]), int.Parse(args[5]))));
            }
            else if (args.Length == 2 && args[0] == "--validate")
            {
                Viewport.Read(args[1]);
                Console.WriteLine("Valid overlay profile.");
            }
            else if (args.Length == 2 && args[0] == "--capture")
                CaptureGame(args[1]);
            else if (args.Length == 3 && args[0] == "--verify-image")
            {
                Viewport view = Viewport.Read(args[1]);
                using (var image = new Bitmap(args[2]))
                {
                    if (image.Size != view.ClientSize) throw new ArgumentException("Screenshot size differs from the calibrated client.");
                    using (Bitmap cropped = image.Clone(view.Map, image.PixelFormat))
                        if (!view.Matches(cropped)) throw new ArgumentException("Screenshot differs from the map fingerprint.");
                }
                Console.WriteLine("Screenshot matches the calibrated map view.");
            }
            else if (args.Length == 4 && args[0] == "--readout")
            {
                Viewport view = Viewport.Read(args[1]);
                var pixel = new Point(int.Parse(args[2]), int.Parse(args[3]));
                if (!view.Map.Contains(pixel)) throw new ArgumentException("Pixel is outside the calibrated view.");
                Console.WriteLine(view.Readout(pixel));
            }
            else if (args.Length == 1)
            {
                Viewport view = Viewport.Read(args[0]);
                EnableDisplayCoordinates();
                Application.EnableVisualStyles();
                using (var overlay = new Overlay(view)) overlay.Run();
            }
            else
            {
                Console.Error.WriteLine("Use --capture NEW_IMAGE, --fingerprint IMAGE X Y WIDTH HEIGHT, --validate PROFILE, --verify-image PROFILE IMAGE, --readout PROFILE X Y, or PROFILE.");
                return 2;
            }
            return 0;
        }
        catch (Exception error)
        {
            Console.Error.WriteLine(error.Message);
            return 1;
        }
    }
}
