// Leaflet 지도 생성
const map = L.map('map', { zoomControl: false, zoomSnap: 0.1, attributionControl: false }).setView([-7.46, 41.25], 7.5);
L.tileLayer('https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}', {
    maxZoom: 19,
    crs: L.CRS.EPSG4326
}).addTo(map);
map.doubleClickZoom.disable();

$(document).ready(function (){
    getTafiriMenu()
    getLeafletCustom()
})

// custom layer 생성
function getLeafletCustom(){

    // gee editor
    let editor = ace.edit("editor_panel");
    editor.setTheme("ace/theme/monokai");
    editor.session.setMode("ace/mode/javascript");

    let editorContainer = document.getElementById("editor_panel")
    L.DomEvent.disableClickPropagation(editorContainer);
    L.DomEvent.disableScrollPropagation(editorContainer);

    $("#edit").click(function() {
        $('#editor_panel').toggle()

        if ($('#editor_panel').is(':visible')) {
            $(this).text('Close')
        } else {
            $(this).text('Editor')
        }
    })
}