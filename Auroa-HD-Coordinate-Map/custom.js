/* variables.js */
const defaultSettings={general:{autoFlyMarker:!1,autoOpenPopup:!0,completedOpacity:0.2,lastMapsSearch:null,showCompletedChecklist:!0,showCompletedMap:!1,showNotes:!0,showPolylinesHover:!1,showPolylinesToggle:!1,showPolygonsHover:!1,showPolygonsToggle:!1,showSidebar:!0,showTooltip:!0,showZoneLabel:!0,sidebarElement:"Use",tileOpacity:1,tileSaturation:1,},uiDesktop:{markerIconSize:1,popupWidth:580,popupHeight:685,showControlPanel:!0,showFullscreen:!1,showSidebarButtons:!0,sidebarButtonSize:1,},uiMobile:{markerIconSize:1.5,popupWidth:200,popupHeight:400,showControlPanel:!0,showFullscreen:!1,showSidebarButtons:!1,sidebarButtonSize:1.5,},map:{checklistLayer:null,lastMapSearch:null,mapLegend:[],tileLayer:0,}};const uiProfile=(/(android|bb\d+|meego).+mobile|avantgo|bada\/|blackberry|blazer|compal|elaine|fennec|hiptop|iemobile|ip(hone|od)|ipad|iris|kindle|Android|Silk|lge |maemo|midp|mmp|netfront|opera m(ob|in)i|palm( os)?|phone|p(ixi|re)\/|plucker|pocket|psp|series(4|6)0|symbian|treo|up\.(browser|link)|vodafone|wap|windows (ce|phone)|xda|xiino/i.test(navigator.userAgent)||/1207|6310|6590|3gso|4thp|50[1-6]i|770s|802s|a wa|abac|ac(er|oo|s\-)|ai(ko|rn)|al(av|ca|co)|amoi|an(ex|ny|yw)|aptu|ar(ch|go)|as(te|us)|attw|au(di|\-m|r |s )|avan|be(ck|ll|nq)|bi(lb|rd)|bl(ac|az)|br(e|v)w|bumb|bw\-(n|u)|c55\/|capi|ccwa|cdm\-|cell|chtm|cldc|cmd\-|co(mp|nd)|craw|da(it|ll|ng)|dbte|dc\-s|devi|dica|dmob|do(c|p)o|ds(12|\-d)|el(49|ai)|em(l2|ul)|er(ic|k0)|esl8|ez([4-7]0|os|wa|ze)|fetc|fly(\-|_)|g1 u|g560|gene|gf\-5|g\-mo|go(\.w|od)|gr(ad|un)|haie|hcit|hd\-(m|p|t)|hei\-|hi(pt|ta)|hp( i|ip)|hs\-c|ht(c(\-| |_|a|g|p|s|t)|tp)|hu(aw|tc)|i\-(20|go|ma)|i230|iac( |\-|\/)|ibro|idea|ig01|ikom|im1k|inno|ipaq|iris|ja(t|v)a|jbro|jemu|jigs|kddi|keji|kgt( |\/)|klon|kpt |kwc\-|kyo(c|k)|le(no|xi)|lg( g|\/(k|l|u)|50|54|\-[a-w])|libw|lynx|m1\-w|m3ga|m50\/|ma(te|ui|xo)|mc(01|21|ca)|m\-cr|me(rc|ri)|mi(o8|oa|ts)|mmef|mo(01|02|bi|de|do|t(\-| |o|v)|zz)|mt(50|p1|v )|mwbp|mywa|n10[0-2]|n20[2-3]|n30(0|2)|n50(0|2|5)|n7(0(0|1)|10)|ne((c|m)\-|on|tf|wf|wg|wt)|nok(6|i)|nzph|o2im|op(ti|wv)|oran|owg1|p800|pan(a|d|t)|pdxg|pg(13|\-([1-8]|c))|phil|pire|pl(ay|uc)|pn\-2|po(ck|rt|se)|prox|psio|pt\-g|qa\-a|qc(07|12|21|32|60|\-[2-7]|i\-)|qtek|r380|r600|raks|rim9|ro(ve|zo)|s55\/|sa(ge|ma|mm|ms|ny|va)|sc(01|h\-|oo|p\-)|sdk\/|se(c(\-|0|1)|47|mc|nd|ri)|sgh\-|shar|sie(\-|m)|sk\-0|sl(45|id)|sm(al|ar|b3|it|t5)|so(ft|ny)|sp(01|h\-|v\-|v )|sy(01|mb)|t2(18|50)|t6(00|10|18)|ta(gt|lk)|tcl\-|tdg\-|tel(i|m)|tim\-|t\-mo|to(pl|sh)|ts(70|m\-|m3|m5)|tx\-9|up(\.b|g1|si)|utst|v400|v750|veri|vi(rg|te)|vk(40|5[0-3]|\-v)|vm40|voda|vulc|vx(52|53|60|61|70|80|81|83|85|98)|w3c(\-| )|webc|whit|wi(g |nc|nw)|wmlb|wonu|x700|yas\-|your|zeto|zte\-/i.test(navigator.userAgent.substr(0,4)))?'uiMobile':'uiDesktop';let map;let mapLegend=[];let plTL=new L.LayerGroup();let pgTL=new L.LayerGroup();let m=[];let i=[];let l=[];let t=[];let plH=[];let plT=[];let pgH=[];let pgT=[];let n=[];const minWeight=6;const nColors=['blue','green','red','orange','yellow','white'];const sidebarElements=['Hom','Leg','Til','Che','Use','Opt','Not','Map','Cre','Sea','Dev'];const popupModeWidth=380;const reqProMsg='Requires a PRO-Account';const fillDetailsMsg='Please fill out all details';const sggURL='https://swissgameguides.com';let showSidebar=defaultSettings.general.showSidebar;let showTooltip=defaultSettings.general.showTooltip;let showCompletedMap=defaultSettings.general.showCompletedMap;let showCompletedChecklist=defaultSettings.general.showCompletedChecklist;let autoOpenPopup=defaultSettings.general.autoOpenPopup;let autoFlyMarker=defaultSettings.general.autoFlyMarker;let showPolylinesHover=defaultSettings.general.showPolygonsHover;let showPolylinesToggle=defaultSettings.general.showPolylinesToggle;let showPolygonsHover=defaultSettings.general.showPolygonsHover;let showPolygonsToggle=defaultSettings.general.showPolygonsToggle;let showZoneLabel=defaultSettings.general.showZoneLabel;let showControlPanel=defaultSettings[uiProfile].showControlPanel;let showFullscreen=defaultSettings[uiProfile].showFullscreen;let showNotes=defaultSettings.map.showNotes;let cSidebarElement=defaultSettings.general.sidebarElement;let cMapLegend=defaultSettings.map.mapLegend;let cTileLayer=defaultSettings.map.tileLayer;let mOpacity=defaultSettings.general.completedOpacity;let popupMaxWidth=defaultSettings[uiProfile].popupWidth;let popupMaxHeight=defaultSettings[uiProfile].popupHeight;let cPopupID;let cPolygon;let cShape=[];let cShapePreview=[];let previewShape;let nMarker;let nMarkers=[];let nLayer=new L.LayerGroup();let nColor='blue';let nIcons=[];let nEditID;let searchResults=[];let targetCircle;let targetCircleCoord;let devMarker;let lastFlyDest;let popupAdjusted=!1;let elem=document.documentElement;let termsAndConditions=!1;for(let x in nColors){nIcons[nColors[x]]=L.icon({iconUrl:'media/icons/note_'+nColors[x]+'.png',original:[22,28],iconSize:[22,28],popupAnchor:[0,23]})}
for(let x in iD){i[iD[x][0]]=L.icon({iconUrl:'media/icons/'+iD[x][0]+'.png',original:iD[x][1],iconSize:iD[x][1],popupAnchor:[0,-(parseInt(iD[x][1][1]/2)+1)]})}
toastr.options={'limit':1,'showDuration':300,'hideDuration':1000,'timeOut':5000,'extendedTimeOut':1000,'closeButton':!1,'debug':!1,'newestOnTop':!0,'progressBar':!0,'preventDuplicates':!0,'onclick':null,'showEasing':'swing','hideEasing':'linear','showMethod':'fadeIn','hideMethod':'fadeOut','positionClass':'toast-bottom-right'};lightbox.option({'alwaysShowNavOnTouchDevices':!0,'albumLabel':'Image %1/%2','fadeDuration':400,'imageFadeDuration':400,'positionFromTop':35,'resizeDuration':0});let popupSettings={maxWidth:popupMaxWidth,minWidth:(popupMaxWidth-20),maxHeight:popupMaxHeight,autoPanPaddingTopLeft:L.point(80,5),autoPanPaddingBottomRight:L.point(50,5),closeButton:!1,className:'popup'}

/* creation.js */
function launch(){createMap();createMapLegend();createTileLayersList();createChecklistMenu();createMapsList();createUpdateHistory();createVectorMenu();createMarkers();createPolylinesHover();createPolylinesToggle();createPolygonsHover();createPolygonsToggle();updatePolylineWeight();fb_initializeAuthentication();setupStripeCheckoutHandler();parseURLParameters();checkMobileLayout()}
function setupData(){displaySidebarElement(cSidebarElement);setTileLayer(cTileLayer);setProgressAll();addMarkers();addLayers();showSidebar?showSidebarTrue():showSidebarFalse();showTooltip?showTooltipTrue():showTooltipFalse();showCompletedMap?showCompletedMapTrue():showCompletedMapFalse();showCompletedChecklist?showCompletedChecklistTrue():showCompletedChecklistFalse();autoOpenPopup?autoOpenPopupTrue():autoOpenPopupFalse();autoFlyMarker?autoFlyMarkerTrue():autoFlyMarkerFalse();showPolylinesHover?showPolylinesHoverTrue():showPolylinesHoverFalse();showPolylinesToggle?showPolylinesToggleTrue():showPolylinesToggleFalse();showPolygonsHover?showPolygonsHoverTrue():showPolygonsHoverFalse();showPolygonsToggle?showPolygonsToggleTrue():showPolygonsToggleFalse();showZoneLabel?showZoneLabelTrue():showZoneLabelFalse();showControlPanel?showZoneLabelTrue():showZoneLabelFalse();showFullscreen?showFullscreenTrue():doNothing();getElCl('main').remove('blur')}
function createMap(){let crs=L.CRS.Simple;crs.transformation=new L.Transformation(1,0,1,0);crs.scale=(zoom)=>{return Math.pow(2,zoom)/mapMinResolution};crs.zoom=(scale)=>{return Math.log(scale*mapMinResolution)/Math.LN2};map=new L.Map('map',{maxZoom:mapMaxZoom,minZoom:mapMinZoom,crs:crs,zoomControl:!1,attributionControl:!1,renderer:L.svg({padding:100}),doubleClickZoom:!1,});map.fitBounds([crs.unproject(L.point(mapExtent[2],mapExtent[3])),crs.unproject(L.point(mapExtent[0],mapExtent[1]))]);map.on('zoom',updateZoomButtons);map.on('zoom',updatePolylineWeight);map.on('mouseout',unhighlightPolygon);map.on('mousemove',removeCircle);map.on('contextmenu',doNothing);for(let layerID in mD){l.push(new L.LayerGroup());cMapLegend[layerID]=!0}
for(let tileID in tD)
t.push(L.tileLayer('media/tiles/'+tD[tileID]+'/{z}/{x}/{y}.jpg',{bounds:L.latLngBounds(L.latLng(mapExtent[0],mapExtent[3]),L.latLng(mapExtent[1],mapExtent[2])),noWrap:!0,className:'saturation',edgeBufferTiles:1}));let originalInitTile=L.GridLayer.prototype._initTile;L.GridLayer.include({_initTile:function(tile){originalInitTile.call(this,tile);let tileSize=this.getTileSize();tile.style.width=tileSize.x+1+'px';tile.style.height=tileSize.y+1+'px'}})}
function createMapLegend(){let HTML='';for(let blockID in b){HTML+='<h2 id="block'+blockID+'" onclick="blockToggle('+blockID+')">'+b[blockID][3]+'</h2><table>';for(let layerID=b[blockID][1];layerID<=b[blockID][2];layerID++){HTML+='<tr id="mlLayer'+layerID+'" class="selected" onclick="markerLayerToggle('+layerID+')">'+'<td><img src="media/icons/'+lD[layerID][1]+'.png"></td>'+'<td>'+lD[layerID][0]+'</td>'+'<td id="mlProg'+layerID+'" class="incomplete"></td>'+'<td>/</td>'+'<td>'+mD[layerID].length+'</td>'+'</tr>'}
HTML+='</table>'}
setElHTML('mapLegend',HTML)}
function createTileLayersList(){let HTML='';for(let tileID in tD){HTML+='<div class="box">'+'<div class="deselected" id="tile'+tileID+'" onclick="setTileLayer('+tileID+')">'+'<h2>'+tD[tileID]+'</h2>'+'<img src="media/layers/'+tileID+'.png">'+'</div>'+'</div>'}
setElHTML('tileLayers',HTML)}
function createChecklistMenu(){let HTML='<select id="checklistMenu" onchange="updateChecklist()">'+'<option disabled selected value="unselectable">-- select category --</option>';for(let blockID in b){HTML+='<optgroup label="'+b[blockID][3]+'">';for(let layerID=b[blockID][1];layerID<=b[blockID][2];layerID++)
HTML+='<option value="'+layerID+'">'+lD[layerID][0]+'</option>';HTML+='</optgroup>'}
HTML+='</select>';setElHTML('checklistSelection',HTML)}
function createMapsList(){let HTML='';for(let mapID in products){let cMap=products[mapID];let mapURL=sggURL+'/maps/'+cMap.url+'/interactive_map.html';HTML+='<div id="map-'+mapID+'" class="mapsList" onclick=openLinkNewTab("'+mapURL+'")>'+'<span class="title">'+cMap.name+'</span>'+'<span class="preview">'+'<img src="'+sggURL+'/source/products/images/'+cMap.id+'.jpg">'+'</span>'+'<div id="shop-'+mapID+'"></div>'+'</div>'}
setElHTML("interactiveMaps",HTML)}
function createUpdateHistory(){let HTML='';for(let updateID in updates){HTML+='<details class="update">'+'<summary>'+'<span class="version">'+updates[updateID][0]+'</span>'+'<span class="date">'+updates[updateID][1]+'</span>'+'</summary>'+updates[updateID][2]+'</details>'}
setElHTML('updateHistory',HTML)}
function createVectorMenu(){if(plHD.length>0){setElHTML('plH_Label',vectorNames.plH);getElCl('plH_Box').remove('hidden')}
if(plTD.length>0){setElHTML('plT_Label',vectorNames.plT);getElCl('plT_Box').remove('hidden')}
if(pgHD.length>0){setElHTML('pgH_Label',vectorNames.pgH);getElCl('pgH_Box').remove('hidden')}
if(pgTD.length>0){setElHTML('pgT_Label',vectorNames.pgT);getElCl('pgT_Box').remove('hidden');getElCl('szl_Box').remove('hidden')}}
function createMarkers(){for(let layerID in mD){for(let markerID in mD[layerID]){const cMarker=mD[layerID][markerID];const key=cMarker[0];m[key]=new L.Marker(cMarker[1],{id:key,icon:i[cMarker[2]],title:cMarker[3],layerID:layerID,markerID:markerID,completed:!1});m[key].bindTooltip(cMarker[3],{opacity:1,direction:'top',className:'tooltip'});m[key].on('tooltipopen',()=>{if(!showTooltip||m[key].isPopupOpen())m[key].closeTooltip()});m[key].on('click',()=>{bindPopup(layerID,markerID)});m[key].on('contextmenu',()=>{completedMarkerToggle(layerID,markerID)});m[key].on('popupopen',()=>{cPopupID=key;m[key].closeTooltip()});m[key].on('popupclose',()=>{cPopupID=null});l[layerID].addLayer(m[key])}}
updateMarkerOffset()}
function createPolylinesHover(){for(let x in plHD){plH[x]=new L.Polyline(plHD[x][1],{color:plHD[x][2],weight:plHD[x][3],smoothFactor:0});m[plHD[x][0]].on("mouseover",()=>{if(showPolylinesHover)plH[x].addTo(map)});m[plHD[x][0]].on("mouseout",()=>{plH[x].removeFrom(map)})}}
function createPolylinesToggle(){for(let x in plTD)
plT[x]=new L.Polyline(plTD[x][0],{color:plTD[x][1],weight:plTD[x][2],smoothFactor:0}).addTo(plTL)}
function createPolygonsHover(){for(let x in pgHD){pgH[x]=new L.Polygon(pgHD[x][1],{color:pgHD[x][2],opacity:pgHD[x][3],weight:pgHD[x][4],fillColor:pgHD[x][5],fillOpacity:pgHD[x][6],smoothFactor:0});m[pgHD[x][0]].on("mouseover",()=>{if(showPolygonsHover)pgH[x].addTo(map)});m[pgHD[x][0]].on("mouseout",()=>{pgH[x].removeFrom(map)})}}
function createPolygonsToggle(){for(let x in pgTD){pgT[x]=new L.Polygon(pgTD[x][1],{color:pgTD[x][2],opacity:pgTD[x][3],weight:pgTD[x][4],fillColor:pgTD[x][5],fillOpacity:pgTD[x][6],smoothFactor:0}).addTo(pgTL);pgT[x].on('mouseover',()=>{highlightPolygon(x)});pgT[x].on('click',()=>{map.flyToBounds(pgT[x].getBounds())})}}

/* interface.js */
function setSidebarElement(elementID){if(!showSidebar){showSidebarTrue();fb_showSidebar()}
displaySidebarElement(elementID);fb_sidebarElement()}
function displaySidebarElement(elementID){cSidebarElement=elementID;for(let x in sidebarElements){getElCl('sbElm'+sidebarElements[x]).add('hidden');getElCl('sbBtn'+sidebarElements[x]).remove('selected')}
getElCl('sbElm'+elementID).remove('hidden');getElCl('sbBtn'+elementID).add('selected')}
function setProgress(layerID){let progress=0;const elem=['mlProg','clProg'];for(let markerID in mD[layerID])
if(m[mD[layerID][markerID][0]].options.completed===!0)
progress++;for(let x in elem){try{const cElem=getElCl(elem[x]+layerID);progress>=mD[layerID].length?cElem.add('completed'):cElem.remove('completed');setElHTML(elem[x]+layerID,progress)}catch{}}}
function setProgressAll(){for(let layerID in mD)
setProgress(layerID)}
function markerLayerTrue(layerID){const elem=['mlLayer','clLayer'];for(let x in elem){try{getElCl(elem[x]+layerID).remove('deselected');getElCl(elem[x]+layerID).add('selected')}catch{}}
map.addLayer(l[layerID]);updateBlocks()}
function markerLayerFalse(layerID){const elem=['mlLayer','clLayer'];for(let x in elem){try{getElCl(elem[x]+layerID).remove('selected');getElCl(elem[x]+layerID).add('deselected')}catch{}}
map.removeLayer(l[layerID]);updateBlocks()}
function markerLayerToggle(layerID){map.hasLayer(l[layerID])?markerLayerFalse(layerID):markerLayerTrue(layerID);removeTitleAttribute();fb_mapLegend()}
function allMarkerLayerTrue(){for(let layerID in mD)
markerLayerTrue(layerID);updateBlocks();removeTitleAttribute();fb_mapLegend()}
function allMarkerLayerFalse(){for(let layerID in mD)
markerLayerFalse(layerID);updateBlocks();fb_mapLegend();}
function blockTrue(blockID){for(let layerID=b[blockID][1];layerID<=b[blockID][2];layerID++)
markerLayerTrue(layerID);}
function blockFalse(blockID){for(let layerID=b[blockID][1];layerID<=b[blockID][2];layerID++)
markerLayerFalse(layerID);}
function blockToggle(blockID){b[blockID][0]=!b[blockID][0]?blockTrue(blockID):blockFalse(blockID);updateBlocks();removeTitleAttribute();fb_mapLegend()}
function updateBlocks(){for(let blockID in b){let cBlock=b[blockID];cBlock[0]=!1;for(let layerID=cBlock[1];layerID<=cBlock[2];layerID++)
if(map.hasLayer(l[layerID]))cBlock[0]=!0;cBlock[0]?getElCl('block'+blockID).remove('unchecked'):getElCl('block'+blockID).add('unchecked')}}
function setTileLayer(tileID){cTileLayer=tileID;for(let n in t)
getElCl('tile'+n).remove('selected');if(!map.hasLayer(t[tileID]))map.addLayer(t[tileID]);t[tileID].bringToFront();getElCl('tile'+tileID).add('selected');setTimeout(()=>{for(let n in t)
if(parseInt(n)!==parseInt(cTileLayer))map.removeLayer(t[n]);},2000);fb_tileLayer();}
function updateChecklistSummary(layerID){let className=map.hasLayer(l[layerID])?'selected':'deselected';try{setElHTML('checklistSummary','<table>'+'<tr id="clLayer'+layerID+'" class="'+className+'" onclick="markerLayerToggle('+layerID+')">'+'<td><img src="media/icons/'+lD[layerID][1]+'.png"></td>'+'<td>'+lD[layerID][0]+'</td>'+'<td id="clProg'+layerID+'" class="incomplete"></td>'+'<td>/</td>'+'<td>'+mD[layerID].length+'</td>'+'</tr>'+'</table>')}catch{}
setProgress(layerID)}
function updateChecklist(){const layerID=parseInt(getEl('checklistMenu').value);updateChecklistSummary(layerID);let innerHTML='';for(let markerID in mD[layerID]){const mData=mD[layerID][markerID];const mDone=m[mData[0]].options.completed===!0;const show=(mDone&&!showCompletedChecklist)?' hidden':'';const className=mDone?'completed':'';const box=mDone?'ok':'empty';const idD='-'+layerID+'-'+markerID;const idC=layerID+','+markerID;let mTitle=mData[3];if(mData[3].includes(": "))
mTitle=mData[3].substring(mData[3].indexOf(":")+2);if(mData[3].includes(" #"))
mTitle=mData[3].substring(mData[3].indexOf("#"));innerHTML+='<div id="clItem'+idD+'" class="item'+show+'" onmouseover="addCircle('+mData[1][0]+','+mData[1][1]+')" onmouseout="removeCircle()">'+'<div id="clLink'+idD+'" class="'+className+'" onclick="flyToMarker('+idC+')">'+'<span class="icon">'+'<img src="'+i[mData[2]].options.iconUrl+'">'+'</span>'+'<span class="title">'+mTitle+'</span>'+'</div>'+'<span class="checkbox" onclick="completedMarkerToggle('+idC+')">'+'<img id="clCheckbox'+idD+'" src="media/glyphicons/box_'+box+'.png">'+'</span>'+'</div>'}
setElHTML('checklistList',innerHTML)}
function loadUserElement(selElemID){const elem=['login','register','change-password','forgot-password'];for(let x in elem){getElCl('user-'+elem[x]).add('hidden');getEl('user-'+elem[x]+'-form').reset()}
getElCl('user-status').add('hidden');getElCl(selElemID).remove('hidden')}
function termsAndConditionsTrue(){setOptionChecked('termsAndConditions');termsAndConditions=!0}
function termsAndConditionsFalse(){setOptionUnchecked('termsAndConditions');termsAndConditions=!1}
function termsAndConditionsToggle(){termsAndConditions?termsAndConditionsFalse():termsAndConditionsTrue()}
function setupStripeCheckoutHandler(){stripeCheckoutHandler=StripeCheckout.configure({key:stripeKey,image:'https://swissgameguides.com/media/website/general/logos/sgg_logo.jpg',locale:'auto',token:function(token){toastr.info("Processing payment");let createStripeChargeForMap=fn.httpsCallable("createStripeChargeForMap");createStripeChargeForMap({productID:PRODUCT_ID,token:token}).then((response)=>{toastr.remove();toastr.success(response.data)}).catch(()=>{toastr.error("Purchase failed")})}});$('#start-stripe-checkout').on('click',function(e){if(au.currentUser){const price=products[PRODUCT_ID].price;stripeCheckoutHandler.open({name:"SwissGameGuides",description:products[PRODUCT_ID].desc,amount:parseInt(price.replace(".","")),email:au.currentUser.email});e.preventDefault()}else{toastr.info("Please sign in or register first")}});setElHTML('start-stripe-checkout','Purchase PRO for $'+products[PRODUCT_ID].price);$(window).on('popstate',function(){stripeCheckoutHandler.close()})}
function loadOptionElement(selElemID){let elem=['empty','settings','progress'];for(let x in elem){getElCl('user-data-confirm-'+elem[x]).add('hidden')}
getElCl('user-data-confirm-'+selElemID).remove('hidden')}
function resetSettings(){loadOptionElement('empty');fb_resetSettings()}
function loadNoteElement(selElemID){const elem=["notes","create-note","edit-note"];for(let x in elem)
getElCl(elem[x]).add("hidden");getElCl(selElemID).remove("hidden")}
function rebuildNoteList(){let innerHTML='';for(let nId in nMarkers)
nMarkers[nId].removeFrom(map);nMarkers=[];for(let nId in n)
nMarkers[nId]=new L.Marker(n[nId].coordinates,{icon:nIcons[n[nId].icon],draggable:!0}).addTo(nLayer);for(let noteID in n){const coord=n[noteID].coordinates[0]+','+n[noteID].coordinates[1];innerHTML+='<div class="item" onmouseover="addCircle('+coord+')" onmouseout="removeCircle()">'+'<div onclick="map.flyTo(['+n[noteID].coordinates+'], mapMaxZoom)">'+'<span class="icon">'+'<img src="media/icons/note_'+n[noteID].icon+'.png">'+'</span>'+'<span class="title">'+n[noteID].title+'</span>'+'</div>'+'<span class="edit" onclick="showEditNote(n['+noteID+'])">'+'<img src="media/glyphicons/box_edit.png">'+'</span>'+'<span class="delete" onclick="fb_deleteNote('+n[noteID].id+')">'+'<img src="media/glyphicons/box_trash.png">'+'</span>'+'</div>'}
setElHTML('note-list',innerHTML)}
function addNote(){if(au.currentUser){toastr.info("Place marker on map");getElCl("addNote").add("hidden");getElCl("addNote-cancel").remove("hidden");map.on("click",function addNoteMarker(e){loadNoteElement("create-note");try{nMarker.removeFrom(map)}catch{}
updateNoteIcons("create","blue");nMarker=new L.Marker(e.latlng,{icon:nIcons.blue,draggable:!0}).addTo(map);nMarker.setZIndexOffset(100)})}else{toastr.error(reqProMsg)}}
function createNote(){if(au.currentUser){if(getEl('create-note-title').value.length<1){toastr.error('Note title can not be empty')}else{fb_createNote({title:getEl('create-note-title').value,description:getEl('create-note-description').value,coordinates:[parseInt(nMarker.getLatLng().lat),parseInt(nMarker.getLatLng().lng)],icon:nColor,})}}else{toastr.error(reqProMsg)}}
function cancelNote(){loadNoteElement('notes');getElCl('addNote').remove('hidden');getElCl('addNote-cancel').add('hidden');getEl('create-note-title').value='';getEl('create-note-description').value='';try{nMarker.removeFrom(map);nMarker=null;removeFunctionFromEventList(map._events.click,'addNoteMarker')}catch{}}
function showEditNote(note){if(au.currentUser){nEditID=note.id;loadNoteElement('edit-note');getEl('edit-note-title').value=note.title;getEl('edit-note-description').value=note.description;updateNoteIcons('edit',note.icon);try{nMarker.removeFrom(map)}catch{}
nMarker=new L.Marker(note.coordinates,{icon:nIcons[note.icon],draggable:!0}).addTo(map);map.on("click",function addNoteMarker(e){try{nMarker.removeFrom(map)}catch{}
nMarker=new L.Marker(e.latlng,{icon:nIcons[nColor],draggable:!0}).addTo(map);nMarker.setZIndexOffset(100)})}else{toastr.error(reqProMsg)}}
function updateNote(){if(au.currentUser){if(getEl('edit-note-title').value.length<1){toastr.error('Note title can not be empty')}else{fb_updateNote({id:nEditID,title:getEl('edit-note-title').value,description:getEl('edit-note-description').value,coordinates:[parseInt(nMarker.getLatLng().lat),parseInt(nMarker.getLatLng().lng)],icon:nColor,})}}else{toastr.error(reqProMsg)}}
function updateNoteIcons(iBlock,selColor){nColor=selColor;for(let colorID in nColors)
getElCl(iBlock+'-note-'+nColors[colorID]).remove('selected');getElCl(iBlock+'-note-'+selColor).add('selected');try{nMarker.setIcon(nIcons[selColor])}catch{}}
function searchMaps(searchTerm){for(let mapID in products){const elem=getElCl('map-'+mapID);products[mapID].tags.includes(searchTerm.toLowerCase())?elem.remove('hidden'):elem.add('hidden')}
if(searchTerm==='')getEl('searchMapsField').value=''}
function addShopElements(purchases){removeShopElements();purchases.docs.forEach(doc=>{try{products[doc.id].owned=(doc.data().purchased===!0);if(doc.id===PRODUCT_ID){getEl('user-logo').src='media/glyphicons/user_'+((doc.data().purchased===!0)?'pro':'online')+'.png';getElCl('user-benefits').add('hidden')}}catch{}});for(let x in products)
if(products[x].owned===!0){setElHTML('shop-'+x,'<span class="shop true"><img src="media/glyphicons/purchased.png"></span>')}else{setElHTML('shop-'+x,'<span class="shop false">Pro: <strong>$ '+products[x].price+'</strong></span>')}}
function removeShopElements(){for(let x in products){products[x].owned=!1;setElHTML('shop-'+x,'')}}
function searchMarkers(searchTerm){let innerHTML="No results found for '"+searchTerm+"'";if(searchTerm!==''){searchTerm=searchTerm.toLowerCase();searchResults=[];for(let lID in mD){for(let mID in mD[lID]){const cMarker=mD[lID][mID];const id=cMarker[0].toLowerCase();const lab=cMarker[3].toLowerCase();const pop=cMarker[4].toLowerCase();if(id===searchTerm||lab.includes(searchTerm)||pop.includes(searchTerm))
searchResults.push(cMarker)}}
if(searchResults.length>0){innerHTML='';for(let rID in searchResults){const mData=searchResults[rID];const lID=m[mData[0]].options.layerID;const mID=m[mData[0]].options.markerID;const idD='-'+lID+'-'+mID;const idC=lID+','+mID;innerHTML+='<div id="smItem'+idD+'" class="item" onmouseover="addCircle('+mData[1][0]+','+mData[1][1]+')" onclick="flyToMarker('+idC+')" onmouseout="removeCircle()">'+'<span class="icon">'+'<img src="'+i[mData[2]].options.iconUrl+'">'+'</span>'+'<span class="title">'+mData[3].substring(mData[3].indexOf("#"))+'</span>'+'</div>'}}
setElHTML('searchMarkerResults',innerHTML)}else{setElHTML('searchMarkerResults','Please enter search term')}}
function cancelSearchMarkers(){setElHTML('searchMarkerResults','');getEl('searchMarkerField').value=''}
function startDrawing(shape){setCursorByID('map','pointer');getEl('plCoord').value='';getEl('pgCoord').value='';switch(shape){case "polyline":getElCl("polylineDraw").add("hidden");getElCl("polylineEnd").remove("hidden");getElCl("polygonDraw").remove("hidden");getElCl("polygonEnd").add("hidden");break;case "polygon":getElCl("polygonDraw").add("hidden");getElCl("polygonEnd").remove("hidden");getElCl("polylineDraw").remove("hidden");getElCl("polylineEnd").add("hidden");break}
map.on("click",function addPoint(e){cShape.push(e.latlng)});map.on("mousemove",function updatePoints(e){cShapePreview=[];cShapePreview=[...cShape];cShapePreview.push(e.latlng);updateShape(shape)});map.on("contextmenu",function removePoint(e){cShape.pop();cShapePreview=[];cShapePreview=[...cShape];cShapePreview.push(e.latlng);updateShape(shape)});map.on("dblclick",function endShape(){endDrawing(shape)})}
function updateShape(shape){try{previewShape.removeFrom(map)}catch{}
switch(shape){case'polyline':previewShape=new L.Polyline(cShapePreview,{color:'red',weight:10,smoothFactor:0}).addTo(map);break;case'polygon':previewShape=new L.Polygon(cShapePreview,{color:'red',weight:10,smoothFactor:0}).addTo(map);break}}
function endDrawing(shape){previewShape.removeFrom(map);switch(shape){case 'polyline':getElCl('polylineDraw').remove('hidden');getElCl('polylineEnd').add('hidden');break;case 'polygon':getElCl('polygonDraw').remove('hidden');getElCl('polygonEnd').add('hidden');break}
let output="[";for(let x in cShape){let xCoord=parseInt(cShape[x].lat);let yCoord=parseInt(cShape[x].lng);output+="["+xCoord+","+yCoord+"],"}
output=(output+="]").replace("],]","]]");cShape=[];outputShapeData(shape,output);removeFunctionFromEventList(map._events.click,"addPoint");removeFunctionFromEventList(map._events.mousemove,"updatePoints");removeFunctionFromEventList(map._events.contextmenu,"removePoint");removeFunctionFromEventList(map._events.dblclick,"endShape")}
function outputShapeData(shape,output){switch(shape){case 'polyline':getEl('plCoord').value=output;break;case 'polygon':getEl('pgCoord').value=output;break}}

/* map.js */
function addMarkers(){for(let lID in mD)
for(let mID in mD[lID])
m[mD[lID][mID][0]].options.completed===!1?completedMarkerFalse(m[mD[lID][mID][0]]):completedMarkerTrue(m[mD[lID][mID][0]]);}
function addLayers(){for(let lID in mD)(cMapLegend[lID]!==!1)?markerLayerTrue(lID):markerLayerFalse(lID);removeTitleAttribute()}
function zoomIn(){let newZoomLevel=map.getZoom()+1;newZoomLevel<=mapMaxZoom?map.setZoom(newZoomLevel):map.setZoom(mapMaxZoom)}
function zoomOut(){let newZoomLevel=map.getZoom()-1;newZoomLevel<mapMinZoom?map.setZoom(mapMinZoom):map.setZoom(newZoomLevel)}
function updateZoomButtons(){map.getZoom()===mapMinZoom?getElCl('zoomOut').add('disabled'):getElCl('zoomOut').remove('disabled');map.getZoom()===mapMaxZoom?getElCl('zoomIn').add('disabled'):getElCl('zoomIn').remove('disabled')}
function centerHome(){map.flyToBounds(new L.LatLngBounds(new L.LatLng(0,0),new L.LatLng(mapExtent[1],mapExtent[2])))}
function addZoneLabel(label){if(showZoneLabel){setElHTML('zoneLabel',label);getElCl('zoneLabel').remove("hidden")}}
function removeZoneLabel(){setElHTML('zoneLabel','');getElCl('zoneLabel').add("hidden")}
function flyToMarker(layerID,markerID){try{m[cPopupID].closePopup()}catch{}
let dest=m[mD[layerID][markerID][0]].getLatLng();if(dest===lastFlyDest){centerHome();lastFlyDest=null}else{map.flyTo(dest,mapMaxZoom);lastFlyDest=dest;if(autoOpenPopup){map.once('zoomend',function bindPopupMap(){bindPopup(layerID,markerID)});map.once('click',()=>{removeFunctionFromEventList(map._events.zoomend,'bindPopupMap')})}}}
function flyToNext(cMarker){const nextL=cMarker.options.layerID;const nextM=parseInt(cMarker.options.markerID)+1;if(nextM<mD[nextL].length)
m[mD[nextL][nextM][0]].options.completed!==!0?flyToMarker(nextL,nextM):flyToNext(m[mD[nextL][nextM][0]])}
function bindPopup(lID,mID){popupAdjusted=!1;cPopupID=mD[lID][mID][0];let cMin=popupSettings.minWidth;let content=(cMin<=popupModeWidth)?getPopupContent('MOB',lID,mID):getPopupContent('DES',lID,mID);m[cPopupID].unbindPopup();m[cPopupID].bindPopup(content,popupSettings);m[cPopupID].openPopup()}
function getPopupContent(device,layerID,markerID){let cData=mD[layerID][markerID];let params=layerID+','+markerID;let checkbox=m[cData[0]].options.completed?'ok':'empty';let platform=(device==='DES')?'desktop':'mobile';let image=(!cData[6])?'':'<a href="media/images/'+cData[0]+'.jpg" data-lightbox="image-1">'+'<img class="full" src="media/images/'+cData[0]+'.jpg" onload="adjustPopup()">'+'</a>';let layout=(device==='DES')?cData[4]:cData[5];let content=!!au.currentUser?(image+layout):'<img class="full" src="media/general/popup.jpg">';return''+'<div class="'+platform+'">'+'<div class="boxes">'+'<span class="box link" onclick="copyMarkerLinkToClipboard('+params+')">'+'<img src="media/glyphicons/link.png">'+'</span>'+'<span class="box toggle" onclick="completedMarkerToggle('+params+')">'+'<img id="popup-'+params.replace(",","-")+'" src="media/glyphicons/box_'+checkbox+'.png">'+'</span>'+'</div>'+'<h2>'+cData[3]+'</h2>'+content+'</div>'}
function copyMarkerLinkToClipboard(layerID,markerID){let url=sggURL+'/maps/'+mapURL+'/interactive_map.html?markerID='+mD[layerID][markerID][0];copyStringToClipboard(url);toastr.info("Copied marker link to clipboard")}
function adjustPopup(){if(!popupAdjusted){m[cPopupID].getPopup().update();popupAdjusted=!0}}
function updatePopup(){try{let cPopup=m[cPopupID].getPopup();let lID=m[cPopupID].options.layerID;let mID=m[cPopupID].options.markerID;let oldMode=cPopup.options.minWidth<=popupModeWidth?'MOB':'DES';let newMode=popupSettings.minWidth<=popupModeWidth?'MOB':'DES';if(oldMode!==newMode)
cPopup.setContent((newMode==='DES')?getPopupContent('DES',lID,mID):getPopupContent('MOB',lID,mID));cPopup.options.minWidth=popupSettings.minWidth;cPopup.options.maxWidth=popupSettings.maxWidth;cPopup.options.maxHeight=popupSettings.maxHeight;cPopup.update()}catch{}}
function highlightPolygon(ID){unhighlightPolygon();addZoneLabel(pgTD[ID][0]);pgT[ID].setStyle({fillOpacity:0.05,weight:5});cPolygon=pgT[ID]}
function unhighlightPolygon(){removeZoneLabel();try{cPolygon.setStyle({fillOpacity:0,weight:5})}catch{}}
function updatePolylineWeight(){for(let x in plH)
plH[x].setStyle({weight:calculateWeight(plHD[x][3])});for(let x in plT)
plT[x].setStyle({weight:calculateWeight(plTD[x][2])})}
function calculateWeight(oldWeight){let newWeight=oldWeight/(2**(mapMaxZoom-map.getZoom()));return(newWeight<minWeight)?minWeight:newWeight}
function addCircle(x,y){removeCircle();targetCircleCoord=new L.LatLng(x,y);targetCircle=new L.Marker(targetCircleCoord,{icon:L.icon({iconUrl:'media/icons/red_circle.png',iconSize:[65,65]}),zIndexOffset:-10000,}).addTo(map)}
function removeCircle(){try{targetCircle.removeFrom(map)}catch{}}
function updateMarkerOffset(){for(let lID in mD)
for(let mID in mD[lID])
m[mD[lID][mID][0]]._tooltip.options.offset=[0,-(i[mD[lID][mID][2]].options.iconSize[1]/2+5)];for(let iID in iD)
i[iD[iID][0]].options.popupAnchor=[0,-(i[iD[iID][0]].options.iconSize[1]/2)]}

/* settings.js */
function completedMarkerToggle(layerID,markerID){let cMarker=m[mD[layerID][markerID][0]];cMarker.options.completed===!1?fb_completedMarkerTrue(cMarker):fb_completedMarkerFalse(cMarker)}
function updateIconSize(scale){for(let iconID in iD)
i[iD[iconID][0]].options.iconSize=[i[iD[iconID][0]].options.original[0]*scale,i[iD[iconID][0]].options.original[1]*scale];for(let layerID in mD)
for(let markerID in mD[layerID])
m[mD[layerID][markerID][0]].setIcon(i[mD[layerID][markerID][2]]);updateMarkerOffset();}
function updateCompletedMarkerOpacity(opacity){mOpacity=opacity;for(let layerID in mD)
for(let markerID in mD[layerID])
if(m[mD[layerID][markerID][0]].options.completed===!0)
m[mD[layerID][markerID][0]].setOpacity(opacity);}
function updatePopupWidth(width){popupSettings.minWidth=parseInt(width);popupSettings.maxWidth=parseInt(width)+20;updatePopup()}
function updatePopupHeight(height){popupSettings.maxHeight=parseInt(height);updatePopup()}
function updateOpacity(opacity){for(let tileID in t)
t[tileID].setOpacity(opacity);}
function updateSaturation(greyscale){document.documentElement.style.setProperty('--gs',((1-greyscale)))}
function updateButtonSize(scale){document.documentElement.style.setProperty('--sb-btn-sc',scale)}
function showSidebarTrue(){let resizeMap=setInterval(()=>{map.invalidateSize()},5);setTimeout(()=>{clearInterval(resizeMap)},500);getElCl('sidebar').remove('closed');getElCl('map').remove('closed');setElHTML('toggleSidebar','<img src="media/glyphicons/triangle-left.png">');showSidebar=!0}
function showSidebarFalse(){let resizeMap=setInterval(()=>{map.invalidateSize()},5);setTimeout(()=>{clearInterval(resizeMap)},500);getElCl('sidebar').add('closed');getElCl('map').add('closed');setElHTML('toggleSidebar','<img src="media/glyphicons/triangle-right.png">');showSidebar=!1}
function showSidebarToggle(){showSidebar?showSidebarFalse():showSidebarTrue();fb_showSidebar()}
function showTooltipTrue(){setOptionChecked('showTooltip');showTooltip=!0}
function showTooltipFalse(){setOptionUnchecked('showTooltip');showTooltip=!1}
function showTooltipToggle(){showTooltip?showTooltipFalse():showTooltipTrue();fb_showTooltip()}
function showCompletedMapTrue(){for(let layerID in mD)
for(let markerID in mD[layerID])
if(m[mD[layerID][markerID][0]].options.completed===!0)
m[mD[layerID][markerID][0]].addTo(l[layerID]);setOptionUnchecked('showCompletedMap');removeTitleAttribute();showCompletedMap=!0}
function showCompletedMapFalse(){for(let layerID in mD)
for(let markerID in mD[layerID])
if(m[mD[layerID][markerID][0]].options.completed===!0)
l[layerID].removeLayer(m[mD[layerID][markerID][0]]);setOptionChecked('showCompletedMap');showCompletedMap=!1}
function showCompletedMapToggle(){showCompletedMap?showCompletedMapFalse():showCompletedMapTrue();fb_showCompletedMap()}
function showCompletedChecklistTrue(){setOptionUnchecked('showCompletedChecklist');showCompletedChecklist=!0;updateChecklist()}
function showCompletedChecklistFalse(){setOptionChecked('showCompletedChecklist');showCompletedChecklist=!1;updateChecklist()}
function showCompletedChecklistToggle(){showCompletedChecklist?showCompletedChecklistFalse():showCompletedChecklistTrue();fb_showCompletedChecklist()}
function autoOpenPopupTrue(){setOptionChecked('autoOpenPopup');autoOpenPopup=!0}
function autoOpenPopupFalse(){setOptionUnchecked('autoOpenPopup');autoOpenPopup=!1}
function autoOpenPopupToggle(){autoOpenPopup?autoOpenPopupFalse():autoOpenPopupTrue();fb_autoOpenPopup()}
function autoFlyMarkerTrue(){setOptionChecked('autoFlyMarker');autoFlyMarker=!0}
function autoFlyMarkerFalse(){setOptionUnchecked('autoFlyMarker');autoFlyMarker=!1}
function autoFlyMarkerToggle(){autoFlyMarker?autoFlyMarkerFalse():autoFlyMarkerTrue();fb_autoFlyMarker()}
function showPolylinesHoverTrue(){setOptionChecked('showPolylinesHover');showPolylinesHover=!0}
function showPolylinesHoverFalse(){setOptionUnchecked('showPolylinesHover');showPolylinesHover=!1}
function showPolylinesHoverToggle(){showPolylinesHover?showPolylinesHoverFalse():showPolylinesHoverTrue();fb_showPolylinesHover()}
function showPolylinesToggleTrue(){map.addLayer(plTL);setOptionChecked('showPolylinesToggle');showPolylinesToggle=!0}
function showPolylinesToggleFalse(){map.removeLayer(plTL);setOptionUnchecked('showPolylinesToggle');showPolylinesToggle=!1}
function showPolylinesToggleToggle(){showPolylinesToggle?showPolylinesToggleFalse():showPolylinesToggleTrue();fb_showPolylinesToggle()}
function showPolygonsHoverTrue(){setOptionChecked('showPolygonsHover');showPolygonsHover=!0}
function showPolygonsHoverFalse(){setOptionUnchecked('showPolygonsHover');showPolygonsHover=!1}
function showPolygonsHoverToggle(){showPolygonsHover?showPolygonsHoverFalse():showPolygonsHoverTrue();fb_showPolygonsHover()}
function showPolygonsToggleTrue(){map.addLayer(pgTL);setOptionChecked('showPolygonsToggle');showPolygonsToggle=!0}
function showPolygonsToggleFalse(){map.removeLayer(pgTL);setOptionUnchecked('showPolygonsToggle');showPolygonsToggle=!1}
function showPolygonsToggleToggle(){showPolygonsToggle?showPolygonsToggleFalse():showPolygonsToggleTrue();fb_showPolygonsToggle()}
function showZoneLabelTrue(){setOptionChecked('showZoneLabel');showZoneLabel=!0}
function showZoneLabelFalse(){removeZoneLabel();setOptionUnchecked('showZoneLabel');showZoneLabel=!1}
function showZoneLabelToggle(){showZoneLabel?showZoneLabelFalse():showZoneLabelTrue();fb_showZoneLabel()}
function showControlPanelTrue(){getElCl('controlPanel').remove('hidden');popupSettings.autoPanPaddingBottomRight.x=50;setOptionChecked('showControlPanel');showControlPanel=!0}
function showControlPanelFalse(){getElCl('controlPanel').add('hidden');popupSettings.autoPanPaddingBottomRight.x=5;setOptionUnchecked('showControlPanel');showControlPanel=!1}
function showControlPanelToggle(){showControlPanel?showControlPanelFalse():showControlPanelTrue();fb_showControlPanel()}
function showFullscreenTrue(){if(elem.requestFullscreen){elem.requestFullscreen()}else if(elem.mozRequestFullScreen){elem.mozRequestFullScreen()}else if(elem.webkitRequestFullscreen){elem.webkitRequestFullscreen()}else if(elem.msRequestFullscreen){elem.msRequestFullscreen()}
showFullscreen=!0}
function showFullscreenFalse(){if(document.exitFullscreen){document.exitFullscreen()}else if(document.mozCancelFullScreen){document.mozCancelFullScreen()}else if(document.webkitExitFullscreen){document.webkitExitFullscreen()}else if(document.msExitFullscreen){document.msExitFullscreen()}
showFullscreen=!1}
function showFullscreenToggle(){showFullscreen?showFullscreenFalse():showFullscreenTrue();fb_showFullscreen()}
function devMarkerTrue(){devMarker=L.marker([0,0],{draggable:!0}).addTo(map);devMarker.bindPopup('');devMarker.on('dragend',()=>{let coord=devMarker.getLatLng().toString().replace('LatLng(','').replace(')','');let coordList=coord.split(",");let x=parseInt(coordList[0],10);let y=parseInt(coordList[1],10);let finalCoord=x+","+y;devMarker.getPopup().setContent(finalCoord).openOn(map)});setOptionChecked('devMarker')}
function devMarkerFalse(){map.removeLayer(devMarker);setOptionUnchecked('devMarker')}
function devMarkerToggle(){map.hasLayer(devMarker)?devMarkerFalse():devMarkerTrue()}
function devModeTrue(){getElCl('sbBtn10').remove('hidden')}
function devModeFalse(){getElCl('sbBtn10').add('hidden')}

/* helper.js */
function getEl(id){return document.getElementById(id)}
function getElCl(id){return getEl(id).classList}
function setElHTML(id,html){getEl(id).innerHTML=html}
function setOptionChecked(ID){getEl(ID).src='media/glyphicons/box_checked.png'}
function setOptionUnchecked(ID){getEl(ID).src='media/glyphicons/box_empty.png'}
function removeFunctionFromEventList(eventList,fnName){for(let fnId=eventList.length-1;fnId>=0;fnId--)
if(eventList[fnId].fn.name===fnName)
eventList.splice(fnId,1);}
function setCursorByID(id,cursorStyle){if(document.getElementById&&(getEl(id)))
if(getEl(id).style)getEl(id).style.cursor=cursorStyle}
function copyStringToClipboard(str){let el=document.createElement('textarea');el.value=str;el.setAttribute('readonly','');el.style={position:'absolute',left:'-9999px'};document.body.appendChild(el);el.select();document.execCommand('copy');document.body.removeChild(el);return str}
function removeTitleAttribute(){let images=document.getElementsByTagName('img');for(let x in images){let element=images[x];element.onmouseover=function(){this.setAttribute('org_title',this.title);this.title=''};element.onmouseout=function(){this.title=this.getAttribute('org_title')}}}
function parseURLParameters(){let url=new URL(window.location.href);setTimeout(()=>{try{let cMarker=m[url.searchParams.get('markerID')];flyToMarker(cMarker.options.layerID,cMarker.options.markerID)}catch(error){}},1000)}
function checkMobileLayout(){if(uiProfile==='uiMobile'){getElCl('sbBtn').add('hidden');getElCl('fullscreen').add('hidden');getElCl('mobile-menu').remove('hidden');getElCl('mobile-nav').remove('hidden')}}
function shareFacebook(){openLinkNewTab("https://www.facebook.com/sharer/sharer.php?u=https%3A//swissgameguides.com/maps/"+mapURL+"/interactive_map.html")}
function shareTwitter(){openLinkNewTab("http://twitter.com/share?text="+document.title+"&url=https://swissgameguides.com/maps/"+mapURL+"/interactive_map.html")}
function shareReddit(){openLinkNewTab("http://www.reddit.com/submit?url=https://swissgameguides.com/maps/"+mapURL+"/interactive_map.html&title="+document.title)}
function shareWhatsApp(){openLinkNewTab("whatsapp://send?text=https://swissgameguides.com/maps/"+mapURL+"/interactive_map.html")}
function openLinkNewTab(URL){window.open(URL,'_blank')}
function refreshPage(){location.reload()}
function reloadPage(){location.reload(!0)}
function doNothing(){}

/* firebase.js */
firebase.initializeApp(firebaseConfig);const au=firebase.auth();const db=firebase.firestore();const fn=firebase.functions();let userData;let dbUser;let dbUserSettings;let dbUserMap;let dbUserNotes;let dbUserCompleted;let listenerPurchases;let prevInitialized;function fb_initializeAuthentication(){au.onAuthStateChanged((user)=>{if(user){if(prevInitialized)resetDefault();loadUserElement('user-status');getEl('user-logo').src='media/glyphicons/user_online.png';setElHTML('user-status-text','Logged in as:<br>'+au.currentUser.email);toastr.warning('Loading page');getElCl('benefits-registered').add('hidden');dbUser=db.doc('users/'+au.currentUser.uid);dbUserSettings=dbUser.collection('settings');dbUserMap=dbUser.collection('products/'+PRODUCT_ID+'/maps').doc(MAP_ID);dbUserNotes=dbUserMap.collection('notes');dbUserCompleted=dbUserMap.collection('completedMarkers');listenerPurchases=dbUser.collection('purchases').onSnapshot((purchases)=>{addShopElements(purchases)});dbUserMap.update({lastAccess:+new Date()}).then(()=>{fb_getUserData()}).catch(()=>{dbUserMap.set(defaultSettings.map).then(()=>{fb_getUserData()})})}else{loadUserElement('user-login');getEl('user-logo').src='media/glyphicons/user_offline.png';setElHTML('user-status-text','You are logged out');getElCl('benefits-registered').remove('hidden');getElCl('user-benefits').remove('hidden');if(prevInitialized){userData=null;resetDefault();listenerPurchases();removeShopElements();getEl('checklistMenu').value='unselectable';setElHTML('checklistSummary','');setElHTML('checklistList','');n=[];rebuildNoteList()}
prevInitialized=!0;setupData()}})}
function resetDefault(){for(let layerID in mD){mapLegend[layerID]=!0;for(let markerID in mD[layerID])
completedMarkerFalse(m[mD[layerID][markerID][0]]);}
showSidebar=defaultSettings.general.showSidebar;showTooltip=defaultSettings.general.showTooltip;showCompletedMap=defaultSettings.general.showCompletedMap;showCompletedChecklist=defaultSettings.general.showCompletedChecklist;autoOpenPopup=defaultSettings.general.autoOpenPopup;autoFlyMarker=defaultSettings.general.autoFlyMarker;showPolylinesHover=defaultSettings.general.showPolygonsHover;showPolylinesToggle=defaultSettings.general.showPolylinesToggle;showPolygonsHover=defaultSettings.general.showPolygonsHover;showPolygonsToggle=defaultSettings.general.showPolygonsToggle;showZoneLabel=defaultSettings.general.showZoneLabel;showControlPanel=defaultSettings[uiProfile].showControlPanel;showFullscreen=defaultSettings[uiProfile].showFullscreen;showNotes=defaultSettings.general.showNotes;cSidebarElement=defaultSettings.general.sidebarElement;cMapLegend=defaultSettings.map.mapLegend;cTileLayer=defaultSettings.map.tileLayer;mOpacity=defaultSettings.general.completedOpacity;popupMaxWidth=defaultSettings[uiProfile].popupWidth;popupMaxHeight=defaultSettings[uiProfile].popupHeight;getEl('markerIconSize').value=defaultSettings[uiProfile].markerIconSize;updateIconSize(defaultSettings[uiProfile].markerIconSize);getEl('markerPopupWidth').value=defaultSettings[uiProfile].popupWidth;updatePopupWidth(defaultSettings[uiProfile].popupWidth);getEl('markerPopupHeight').value=defaultSettings[uiProfile].popupHeight;updatePopupHeight(defaultSettings[uiProfile].popupHeight);getEl('completedOpacity').value=defaultSettings.general.completedOpacity;updateCompletedMarkerOpacity(defaultSettings.general.completedOpacity);getEl('tileOpacity').value=defaultSettings.general.tileOpacity;updateOpacity(defaultSettings.general.tileOpacity);getEl('tileSaturation').value=defaultSettings.general.tileSaturation;updateSaturation(defaultSettings.general.tileSaturation);getEl('sidebarButtonSize').value=defaultSettings[uiProfile].sidebarButtonSize;updateButtonSize(defaultSettings[uiProfile].sidebarButtonSize)}
function fb_getUserData(){let promises=[];promises[0]=dbUserSettings.doc('map').get();promises[1]=dbUserSettings.doc('uiDesktop').get();promises[2]=dbUserSettings.doc('uiMobile').get();promises[3]=dbUserMap.get();promises[4]=dbUserCompleted.get();Promise.all(promises).then((snapshots)=>{let completedMarkers=[];snapshots[4].forEach(marker=>{completedMarkers.push(marker.data())});userData={general:snapshots[0].data(),uiDesktop:snapshots[1].data(),uiMobile:snapshots[2].data(),map:snapshots[3].data(),completedMarkers:completedMarkers,};applyUserData();setupData();toastr.remove();toastr.success('Loaded user data from database')});fb_getNotes()}
function applyUserData(){for(let id in userData.completedMarkers){const cMarkerID=userData.completedMarkers[id].markerID;try{m[cMarkerID].options.completed=!0}catch{dbUserCompleted.doc(cMarkerID).delete()}}
showSidebar=userData.general.showSidebar;showTooltip=userData.general.showTooltip;showCompletedMap=userData.general.showCompletedMap;showCompletedChecklist=userData.general.showCompletedChecklist;autoOpenPopup=userData.general.autoOpenPopup;autoFlyMarker=userData.general.autoFlyMarker;showPolylinesHover=userData.general.showPolygonsHover;showPolylinesToggle=userData.general.showPolylinesToggle;showPolygonsHover=userData.general.showPolygonsHover;showPolygonsToggle=userData.general.showPolygonsToggle;showZoneLabel=userData.general.showZoneLabel;showControlPanel=userData[uiProfile].showControlPanel;showFullscreen=userData[uiProfile].showFullscreen;showNotes=userData.general.showNotes;cSidebarElement=userData.general.sidebarElement;cMapLegend=userData.map.mapLegend;cTileLayer=userData.map.tileLayer;mOpacity=userData.general.completedOpacity;popupMaxWidth=userData[uiProfile].popupWidth;popupMaxHeight=userData[uiProfile].popupHeight;getEl('markerIconSize').value=userData[uiProfile].markerIconSize;updateIconSize(userData[uiProfile].markerIconSize);getEl('markerPopupWidth').value=userData[uiProfile].popupWidth;updatePopupWidth(userData[uiProfile].popupWidth);getEl('markerPopupHeight').value=userData[uiProfile].popupHeight;updatePopupHeight(userData[uiProfile].popupHeight);getEl('completedOpacity').value=userData.general.completedOpacity;updateCompletedMarkerOpacity(userData.general.completedOpacity);getEl('tileOpacity').value=userData.general.tileOpacity;updateOpacity(userData.general.tileOpacity);getEl('tileSaturation').value=userData.general.tileSaturation;updateSaturation(userData.general.tileSaturation);getEl('sidebarButtonSize').value=userData[uiProfile].sidebarButtonSize;updateButtonSize(userData[uiProfile].sidebarButtonSize);prevInitialized=!0}
function fb_resetSettings(){if(au.currentUser){dbUserSettings.doc('map').update(defaultSettings.general);dbUserSettings.doc('uiDesktop').update(defaultSettings.uiDesktop);dbUserSettings.doc('uiMobile').update(defaultSettings.uiMobile);dbUserMap.update(defaultSettings.map);toastr.success("Settings reset successfully")}}
function fb_register(){const userName=getEl('register-username').value;const email=getEl('register-email').value;const pw=getEl('register-password').value;const pwConfirm=getEl('register-password-confirm').value;if(termsAndConditions){if(userName.length>0&&email.length>0&&pw.length>0&&pwConfirm.length>0){if(pw===pwConfirm){au.createUserWithEmailAndPassword(email,pw).then(async cred=>{au.currentUser.updateProfile({displayName:userName}).then(()=>{const userDoc=db.collection('users').doc(cred.user.uid);userDoc.get().then(doc=>{if(doc.exists)userDoc.update({userName:userName})})});termsAndConditionsFalse()}).catch((error)=>{showToastrError(error.code)})}else{toastr.error('The confirm password does not match')}}else{toastr.error(fillDetailsMsg)}}else{toastr.error('Please approve terms and conditions')}}
function fb_login(){const email=getEl('login-email').value;const pw=getEl('login-pw').value;if(email.length>0&&pw.length>0){au.signInWithEmailAndPassword(email,pw).then(()=>{}).catch((error)=>{showToastrError(error.code)})}else{toastr.error(fillDetailsMsg)}}
function fb_logout(){if(au.currentUser){au.signOut().then(()=>{userData=[];dbUser=dbUserSettings=dbUserMap=dbUserCompleted=dbUserNotes=null})}}
function fb_changePassword(){const pwOld=getEl('change-password-old').value;const pwNew=getEl('change-password-new').value;const pwNewConfirm=getEl('change-password-new-confirm').value;if(pwOld.length>0&&pwNew.length>0&&pwNewConfirm.length>0){au.signInWithEmailAndPassword(au.currentUser.email,pwOld).then(()=>{if(pwNew===pwNewConfirm){au.currentUser.updatePassword(pwNew).then(()=>{toastr.success('Password changed successfully');loadUserElement('user-status')}).catch(()=>{toastr.error('Password change failed')})}else{toastr.error('The confirm password does not match')}}).catch((error)=>{showToastrError(error.code)})}else{toastr.error(fillDetailsMsg)}}
function fb_resetPassword(){const email=getEl('forgot-password-email').value;if(email.length>0){au.sendPasswordResetEmail(email).then(()=>{toastr.success('Password reset email sent successfully');loadUserElement('user-login')}).catch((error)=>{showToastrError(error.code)})}else{toastr.error(fillDetailsMsg)}}
function fb_showSidebar(){if(au.currentUser)dbUserSettings.doc('map').update({showSidebar:showSidebar})}
function fb_sidebarElement(){if(au.currentUser)dbUserSettings.doc('map').update({sidebarElement:cSidebarElement})}
function fb_showTooltip(){if(au.currentUser)dbUserSettings.doc('map').update({showTooltip:showTooltip})}
function fb_showCompletedMap(){if(au.currentUser)dbUserSettings.doc('map').update({showCompletedMap:showCompletedMap})}
function fb_showCompletedChecklist(){if(au.currentUser)dbUserSettings.doc('map').update({showCompletedChecklist:showCompletedChecklist})}
function fb_completedOpacity(){if(au.currentUser)dbUserSettings.doc('map').update({completedOpacity:mOpacity})}
function fb_tileOpacity(opacity){if(au.currentUser)dbUserSettings.doc('map').update({tileOpacity:opacity})}
function fb_tileSaturation(saturation){if(au.currentUser)dbUserSettings.doc('map').update({tileSaturation:saturation})}
function fb_autoOpenPopup(){if(au.currentUser)dbUserSettings.doc('map').update({autoOpenPopup:autoOpenPopup})}
function fb_autoFlyMarker(){if(au.currentUser)dbUserSettings.doc('map').update({autoFlyMarker:autoFlyMarker})}
function fb_showPolylinesHover(){if(au.currentUser)dbUserSettings.doc('map').update({showPolylinesHover:showPolylinesHover})}
function fb_showPolylinesToggle(){if(au.currentUser)dbUserSettings.doc('map').update({showPolylinesToggle:showPolylinesToggle})}
function fb_showPolygonsHover(){if(au.currentUser)dbUserSettings.doc('map').update({showPolygonsHover:showPolygonsHover})}
function fb_showPolygonsToggle(){if(au.currentUser)dbUserSettings.doc('map').update({showPolygonsToggle:showPolygonsToggle})}
function fb_showZoneLabel(){if(au.currentUser)dbUserSettings.doc('map').update({showZoneLabel:showZoneLabel})}
function fb_iconSize(markerIconSize){if(au.currentUser)dbUserSettings.doc(uiProfile).update({markerIconSize:markerIconSize})}
function fb_popupWidth(){if(au.currentUser)dbUserSettings.doc(uiProfile).update({popupWidth:popupSettings.minWidth})}
function fb_popupHeight(){if(au.currentUser)dbUserSettings.doc(uiProfile).update({popupHeight:popupSettings.maxHeight})}
function fb_showControlPanel(){if(au.currentUser)dbUserSettings.doc(uiProfile).update({showControlPanel:showControlPanel})}
function fb_showFullscreen(){if(au.currentUser)dbUserSettings.doc(uiProfile).update({showFullscreen:showFullscreen})}
function fb_sidebarButtonSize(sidebarButtonSize){if(au.currentUser)dbUserSettings.doc(uiProfile).update({sidebarButtonSize:sidebarButtonSize})}
function fb_mapLegend(){if(au.currentUser)dbUserMap.update({mapLegend:getMapLegend()})}
function fb_tileLayer(){if(au.currentUser)dbUserMap.update({tileLayer:cTileLayer})}
function fb_completedMarkerTrue(marker){if(au.currentUser){dbUserCompleted.doc(marker.options.id).set({markerID:marker.options.id,dateCompleted:+new Date()}).then(()=>{completedMarkerTrue(marker);if(autoFlyMarker)flyToNext(marker)}).catch(()=>{toastr.error(reqProMsg)})}else{toastr.error(reqProMsg)}}
function fb_completedMarkerFalse(marker){if(au.currentUser){dbUserCompleted.doc(marker.options.id).delete().then(()=>{completedMarkerFalse(marker)}).catch(()=>{toastr.error(reqProMsg)})}else{toastr.error(reqProMsg)}}
function fb_getNotes(){dbUserNotes.orderBy('created','desc').get().then((snapshot)=>{n=[];snapshot.docs.forEach(doc=>{n.push(doc.data())});rebuildNoteList()}).catch(()=>{toastr.error('Failed to load user notes')})}
function fb_createNote(note){if(au.currentUser){let noteID=(n.length!==0)?(n[0].id+1):0;dbUserNotes.doc('note_'+noteID).set({id:noteID,title:note.title,description:note.description,coordinates:note.coordinates,icon:note.icon,created:+new Date(),saved:+new Date()}).then(()=>{toastr.success('Note created successfully');fb_getNotes();cancelNote()}).catch(()=>{toastr.error(reqProMsg)})}else{toastr.error(reqProMsg)}}
function fb_updateNote(note){if(au.currentUser){dbUserNotes.doc("note_"+note.id).update({title:note.title,description:note.description,coordinates:note.coordinates,icon:note.icon,saved:+new Date()}).then(()=>{toastr.success('Note updated successfully');fb_getNotes();cancelNote()}).catch(()=>{toastr.error(reqProMsg)})}else{toastr.error(reqProMsg)}}
function fb_deleteNote(noteID){if(au.currentUser){dbUserNotes.doc("note_"+noteID).delete().then(()=>{fb_getNotes()}).catch(()=>{toastr.error(reqProMsg)})}else{toastr.error(reqProMsg)}}
function completedMarkerTrue(marker){const id='-'+marker.options.layerID+'-'+marker.options.markerID;marker.setOpacity(mOpacity);marker.options.completed=!0;if(!showCompletedMap)l[marker.options.layerID].removeLayer(marker);setProgress(marker.options.layerID);try{getElCl('clLink'+id).add('completed');getEl('clCheckbox'+id).src='media/glyphicons/box_ok.png';if(!showCompletedChecklist)getElCl('clItem'+id).add('hidden')}catch{}
try{getEl('popup'+id).src='media/glyphicons/box_ok.png'}catch{}}
function completedMarkerFalse(marker){const id='-'+marker.options.layerID+'-'+marker.options.markerID;marker.setOpacity(1);marker.options.completed=!1;l[marker.options.layerID].addLayer(marker);removeTitleAttribute();setProgress(marker.options.layerID);try{getElCl('clLink'+id).remove('completed');getEl('clCheckbox'+id).src='media/glyphicons/box_empty.png';getElCl('clItem'+id).remove('hidden')}catch{}
try{getEl('popup'+id).src='media/glyphicons/box_empty.png'}catch{}}
function showToastrError(error){switch(error){case 'auth/invalid-email':toastr.error('Please enter valid email address');break;case 'auth/user-not-found':toastr.error('This user does not exist');break;case 'auth/email-already-in-use':toastr.error('This email address is already in use');break;case 'auth/wrong-password':toastr.error('Wrong password');break;case 'auth/weak-password':toastr.error('Please enter stronger password (6+ characters)');break}}
function getMapLegend(){for(let layerID in mD)
mapLegend[layerID]=map.hasLayer(l[layerID]);return mapLegend}