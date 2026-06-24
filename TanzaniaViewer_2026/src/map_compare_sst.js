// 동일한 데이터 타입 비교
const dataType = 'sst';

// storage 정보
const rustfs_info = {
    "bucket_name": "tz-bucket",
    "folder": "web_viewer_img"
}

// Leaflet 지도 생성
const map = L.map('map', { zoomControl: false, zoomSnap: 0.1, attributionControl: false }).setView([-7.16, 41.25], 7.5);
map.doubleClickZoom.disable();

// Leaflet 타일 생성
map.createPane('left')
map.createPane('right')
const leftTileLayer = L.tileLayer('http://mt0.google.com/vt/lyrs=y&hl=en&x={x}&y={y}&z={z}', {
    maxZoom: 19,
    crs: L.CRS.EPSG4326,
    pane: 'left'
}).addTo(map);
const rightTileLayer = L.tileLayer('http://mt0.google.com/vt/lyrs=y&hl=en&x={x}&y={y}&z={z}', {
    maxZoom: 19,
    crs: L.CRS.EPSG4326,
    pane: 'right'
}).addTo(map);
L.control.sideBySide(leftTileLayer, rightTileLayer).addTo(map)

$(document).ready(function () {
    getLeafletCustom();
    selectImage();
    getTafiriMenu();

    // 변경 이벤트 감지
    document.querySelector("#select_left").addEventListener('change', (event) => {
        $("#point_result").css("display", "none");
        selectImage(event.target.value, null)
    })

    document.querySelector("#select_right").addEventListener('change', (event) => {
        $("#point_result").css("display", "none");
        selectImage(null, event.target.value)
    })

    if(dataType=='chl') {
        getColorbar("colorbar_chl", [0.01, 0.1, 1, 10], "right", "mg/m³")
        $("#colorbar_chl").css("display", "block");
    }
    else {
        getColorbar("colorbar_sst", [25, 26, 27, 28, 29, 30, 31, 32], "right", "℃")
        $("#colorbar_sst").css("display", "block");
    }
});

// custom layer 생성
function getLeafletCustom(){

    // 데이터 드롭다운
    const customLayer = L.control({ position: 'topright' });
    customLayer.onAdd = () => {
        let message = ''
        if (dataType=='chl') message = 'Chl-a'
        else message = 'SST'

        const customDiv = L.DomUtil.create('div');
        customDiv.id = 'layer-menu'
        customDiv.innerHTML = `
            <div class="overflow-hidden rounded-2xl border border-gray-200 bg-white px-4 pb-3 pt-4">
                <div class="flex flex-col gap-2 mb-4">
                    <div><h3 class="text-lg font-semibold text-gray-800">` + message + ` 비교</h3></div>
                    <div><span>다른 날짜의 ` + message + ` 데이터를 비교할 수 있습니다. <br>이미지의 특정 좌표를 클릭하면, 데이터 값이 출력됩니다.</span></div>
                </div>
            <div class="text-sm bg-white text-right"><span>Left: </span>` + getImageOverlay('left') + `</div>
            <div class="text-sm bg-white text-right py-1"><span>Right: </span>` + getImageOverlay('right') + `</div>
            <div id="point_result" class="text-right" style="display: none;"></div>                 
        `
        return customDiv;
    }
    customLayer.addTo(map);

    // 컬러바
    const customColorbar = L.control({ position: 'bottomright' });
    customColorbar.onAdd = () => {
        const colorbarDiv = L.DomUtil.create('div', 'colorbar-wrapper');
        colorbarDiv.innerHTML = `
            <canvas class="colorbar" id="colorbar_chl" width="200px" height="380px" style="display: none;"></canvas>
            <canvas class="colorbar" id="colorbar_sst" width="200px" height="380px" style="display: none;"></canvas>
        `
        return colorbarDiv
    }
    customColorbar.addTo(map)

    let customContainer1 = customLayer.getContainer();
    L.DomEvent.disableClickPropagation(customContainer1);
    L.DomEvent.disableScrollPropagation(customContainer1);
    let customContainer2 = customColorbar.getContainer();
    L.DomEvent.disableClickPropagation(customContainer2);
    L.DomEvent.disableScrollPropagation(customContainer2);
}

// 저장된 파일 중 최근 7일 자료 호출
function getImageOverlay(pos) {
    let apiResult = ``;
    $.ajax({
        type: "POST",
        url: "https://tzapi.s-dev.ust21.kr/int/v1/storage/objects_recent",
        contentType: 'application/json',
        dataType: 'json',
        data: JSON.stringify(rustfs_info),
        async: false,
        success : function(res) {
            let objects = res.objects;
            apiResult = `<select id='select_`+pos+`'>`;
            for(let i=0; i<objects.length; i++){
                let filename = objects[i].FileName;
                if (filename.startsWith(dataType)){
                    let targetName = filename.split('/')[1]
                    targetName  = targetName.split('_web.png')[0]
                    let oneData = `<option value="`+targetName+`">`+targetName+`</option>`
                    apiResult += oneData
                }
            }
            apiResult+=`</select>`
        }
    })

    return apiResult
}

// 선택한 이미지 출력
function selectImage(left, right){
    let selectedLeft = document.querySelector("#select_left").value;
    let selectedRight = document.querySelector("#select_right").value;
    if(left) selectedLeft = left;
    if(right) selectedRight = right;

    const latLngBounds = L.latLngBounds([
        [-10.0, 38.2],
        [-4.8, 43]
    ]);

    let imageLeft = 'https://dl.s-dev.ust21.kr/'+rustfs_info.bucket_name+"/"+rustfs_info.folder+"/"+dataType+"/"+selectedLeft+"_web.png";
    let imageRight = 'https://dl.s-dev.ust21.kr/'+rustfs_info.bucket_name+"/"+rustfs_info.folder+"/"+dataType+"/"+selectedRight+"_web.png";

    resetImageLayer();
    L.imageOverlay(imageLeft, latLngBounds, { pane: 'left', interactive: true }).addTo(map)
        .on('click', function(e){
            let lat = e.latlng.lat.toFixed(4);
            let lon = e.latlng.lng.toFixed(4);
            getPoint(lat, lon, imageLeft, imageRight);
        });
    L.imageOverlay(imageRight, latLngBounds, { pane: 'right', interactive: true }).addTo(map)
        .on('click', function(e){
            let lat = e.latlng.lat.toFixed(4);
            let lon = e.latlng.lng.toFixed(4);
            getPoint(lat, lon, imageLeft, imageRight);
        });
}

// 선택한 포인트 출력
function getPoint(lat, lon, left, right){

    // marker
    map.eachLayer((layer) => {
        if(layer instanceof L.Marker) map.removeLayer(layer);
    });
    let redMarker = L.AwesomeMarkers.icon({
        prefix: 'bi',
        icon: 'bi-patch-check',
        markerColor: 'red'
    });
    L.marker([lat, lon], {icon: redMarker}).addTo(map);

    // result
    let leftResult = getPointResult(lat, lon, left)
    let rightResult = getPointResult(lat, lon, right)
    let pointText = `<br><p>[Latitude] ${lat}</p><p>[longtitude]${lon}</p>
                    <p class="font-semibold">Left: ${leftResult}</p>
                    <p class="font-semibold">Right: ${rightResult}</p>`
    $("#point_result").html(pointText);
    $("#point_result").css("display", "block");
}

// 포인트 값 API 호출
function getPointResult(lat, lon, imageName){
    let folder;
    if (dataType == 'sst') folder='sst'
    else folder='chl'

    let ncName = imageName.split(dataType+'/')[1]
    ncName = ncName.split('_web')[0]
    ncName = ncName+'.nc'

    let requestParam = {
        'bucket_name':rustfs_info.bucket_name,
        'folder':folder,
        'img_name':ncName,
        'lat':lat,
        'lon':lon
    }

    let result = 'Nan';
    $.ajax({
        type: "POST",
        url: "https://tzapi.s-dev.ust21.kr/int/v1/storage/objects_point",
        contentType: 'application/json',
        dataType: 'json',
        data: JSON.stringify(requestParam),
        async: false,
        success: function(res){
            result = res.result
        }
    });

    return result
}

// 출력된 위성영상 이미지 초기화
function resetImageLayer(){
    map.eachLayer((layer) => {
        if (layer instanceof L.Marker) {
            map.removeLayer(layer);
        }

        let checkUrl = layer._url;
        if (checkUrl && checkUrl.search('google') == -1) {
            layer.remove();
        }
    });
}