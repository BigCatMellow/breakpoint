document.title = "Ghost Recon Breakpoint - Interactive Map by SwissGameGuides";
const PRODUCT_ID = 'PRODUCT_1';
const MAP_ID = 'MAP_1';
document.documentElement.style.setProperty('--sb-bg', '#1b2922');
const mapURL = 'ghost_recon_breakpoint/auroa';
const mapMinZoom = 0;
const mapMaxZoom = 9
const mapExtent = [0, 30000, 30000, 0];
const mapMaxResolution = 0.25;
const mapMinResolution = Math.pow(2, mapMaxZoom) * mapMaxResolution;
const tD = ["Default",];
let b = [
	[true, 0, 1, "Missions"],
	[true, 2, 4, "Collectibles"],
	[true, 5, 8, "World"],
	[true, 9, 9, "Loot"],
	[true, 10, 14, "Unique Plunders"],
	[true, 15, 15, "Miscellaneous"]
];
const lD = [
	["Main Missions", "main_mission"],
	["Side Missions", "side_mission"],
	["VIP Profiles", "vip_profile"],
	["World Lores", "world_lore"],
	["Stashes", "stash"],
	["Locations", "location"],
	["Bivouacs", "bivouac"],
	["Drones", "behemoth"],
	["Wolves", "wolves"],
	["Chests", "chest"],
	["Blueprints", "blueprint"],
	["Attachments", "attachment"],
	["Equipment", "equipment"],
	["Skill Points", "skill_point"],
	["Skell Credits", "skell_credit"],
	["Clues", "clue"],
];
const updates = [
	["Version 0.15", "30 Nov, 2019", "<p>Content Update</p><ul><li>All markers/categories for: </li><ul><li>Liberty</li><li>Added missing chests</li></ul></ul>"],
	["Version 0.14", "16 Nov, 2019", "<p>Content Update</p><ul><li>All markers/categories for: </li><ul><li>Egg Island</li><li>Added missing chests</li></ul></ul>"],
	["Version 0.13", "16 Nov, 2019", "<p>Content Update</p><ul><li>All markers/categories for: </li><ul><li>New Stirling</li></ul></ul>"],
	["Version 0.12", "3 Nov, 2019", "<p>Content Update</p><ul><li>All markers/categories for: </li><ul><li>Restricted Area 01</li></ul></ul>"],
	["Version 0.11", "27 Oct, 2019", "<p>Content Update</p><ul><li>All markers/categories for: </li><ul><li>Channels</li></ul></ul>"],
	["Version 0.10", "26 Oct, 2019", "<p>Content Update</p><ul><li>All markers/categories for: </li><ul><li>Good Hope Mountain</li></ul></ul>"],
	["Version 0.9", "20 Oct, 2019", "<p>Content Update</p><ul><li>All markers/categories for: </li><ul><li>Whalers Bay</li></ul></ul>"],
	["Version 0.8", "19 Oct, 2019", "<p>Content Update</p><ul><li>All markers/categories for: </li><ul><li>Silent Mountain</li></ul></ul>"],
	["Version 0.7", "18 Oct, 2019", "<p>Content Update</p><ul><li>All markers/categories for: </li><ul><li>Lake Country</li></ul></ul>"],
	["Version 0.6", "14 Oct, 2019", "<p>Content Update</p><ul><li>All markers/categories for: </li><ul><li>New Argyll</li><li>Infinity</li></ul></ul>"],
	["Version 0.5", "13 Oct, 2019", "<p>Content Update</p><ul><li>All markers/categories for: </li><ul><li>Mount Hodgson</li></ul></ul>"],
	["Version 0.4", "12 Oct, 2019", "<p>Content Update</p><ul><li>All markers/categories for: </li><ul><li>Wild Coast</li></ul></ul>"],
	["Version 0.3", "10 Oct, 2019", "<p>Content Update</p><ul><li>All markers/categories for: </li><ul><li>Smuggler Coves</li></ul></ul>"],
	["Version 0.2", "7 Oct, 2019", "<p>Content Update</p><ul><li>All markers/categories for: </li><ul><li>Driftwood Islets</li><li>Cape North</li></ul></ul>"],
	["Version 0.1", "5 Oct, 2019", "<p>Release Version</p><ul><li>Basic Map Setup (Tiles, Legend, Icons etc.)</li><li>All markers/categories for: Fen Bog, Sinking Country</li></ul><p>Software: v 1.0</p>"],
];
const vectorNames = {plH: "Polylines [on Hover]", plT: "Polylines [on Toggle]", pgH: "Polygons [on Hover]", pgT: "Regions"};
