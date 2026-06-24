// storage 정보
const rustfs_info = {
    "bucket_name": "tz-bucket",
    "folder": "web_viewer_img"
}

// Leaflet 지도 생성
const map = L.map('map', { zoomControl: false, zoomSnap: 0.1, attributionControl: false }).setView([-7.16, 41.25], 7.5);
L.tileLayer('http://mt0.google.com/vt/lyrs=y&hl=en&x={x}&y={y}&z={z}', {
    maxZoom: 19,
    crs: L.CRS.EPSG4326
}).addTo(map);
map.doubleClickZoom.disable();

$(document).ready(function () {
    getLeafletCustom();
    generateSliderLabel();
    getTafiriMenu()

    document.querySelector("#select_data").addEventListener('change', (event) => {
        generateSliderLabel(event.target.value)
        slider.value = slider.defaultValue;
    })

    document.querySelector("#clickPlayIcon").addEventListener('click', (event) => {
        sliderPlay()
    })

})

// custom layer 생성
function getLeafletCustom() {
    // 슬라이더
    const customLayer = L.control({ position: 'topright' });
    customLayer.onAdd = () => {
        const customDiv = L.DomUtil.create('div');
        customDiv.id = 'layer-slider'
        customDiv.innerHTML = `
        <div class="overflow-hidden rounded-2xl border border-gray-200 bg-white px-4 pb-3 pt-4">
            <div class="flex flex-col gap-2 mb-4">
                <div><h3 class="text-lg font-semibold text-gray-800">7일 타임 슬라이더</h3></div>
                <div><span>슬라이더를 통해 특정 이미지를 출력합니다.<br>하단 재생 버튼을 통해 재생시킬 수 있습니다.</span></div>
            </div>
            <div class="flex justify-between">
                <select id="select_data">
                    <option class="align-middle" value="chl">Chl-A</option>
                    <option class="align-middle" value="sst">SST</option>
                </select>
                <label id="sliderLabel"></label>
            </div>
            <div class="grid justify-items-center pt-3 pb-1">
                <input type="range" class="w-full" min="0" max="6" value="0" id="slider"/>
                <button id="clickPlayIcon">
                    <i class="bi bi-play-fill"></i>
                </button>
            </div>
        </div>
        `
        return customDiv;
    }
    customLayer.addTo(map);
    let customContainer = customLayer.getContainer();
    L.DomEvent.disableClickPropagation(customContainer);
    L.DomEvent.disableScrollPropagation(customContainer);
}

// 슬라이더 위치에 따른 라벨 출력
let recent_sst = [];
let recent_chl = [];
function generateSliderLabel(paramType) {
    $.ajax({
        type: "POST",
        url: "https://tzapi.s-dev.ust21.kr/int/v1/storage/objects_recent",
        contentType: 'application/json',
        dataType: 'json',
        data: JSON.stringify(rustfs_info),
        async: false,
        success : function(res) {
            let objects = res.objects;
            for(let i=0; i<objects.length; i++){
                let filename = objects[i].FileName;
                filename = filename.replace('_web.png', '')
                if (filename.startsWith('sst')){
                    recent_sst.push(filename.split('/')[1])
                } else if(filename.startsWith('chl')){
                    recent_chl.push(filename.split('/')[1])
                }
            }
        }
    });

    let selectedType = document.querySelector("#select_data").value;
    if(paramType) selectedType = paramType;

    if(selectedType == "sst"){
        $("#sliderLabel").html(recent_sst[0])
        getSelectedImage(selectedType, recent_sst[0])
    } else{
        $("#sliderLabel").html(recent_chl[0])
        getSelectedImage(selectedType, recent_chl[0])
    }

    slider.oninput = function(event) {
        let index = event.target.value;
        let currentLabel = selectedType == 'sst' ? recent_sst[index] : recent_chl[index]
        $("#sliderLabel").html(currentLabel)
        getSelectedImage(selectedType, currentLabel)
    }
}

// 선택한 이미지 출력
function getSelectedImage(type, label){
    resetImageLayer()
    let currentUrl = 'https://dl.s-dev.ust21.kr/'+rustfs_info.bucket_name+"/"+rustfs_info.folder+'/'+type+'/'+label+"_web.png";
    const latLngBounds = L.latLngBounds([
        [-10.0, 38.2],
        [-4.8, 43]
    ]);

    L.imageOverlay(currentUrl, latLngBounds, {
        opacity: 1,
        interactive: true
    }).addTo(map)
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

// 재생
function sliderPlay(){
    let slider = document.querySelector("#slider")
    let selectedType = document.querySelector("#select_data").value;
    let currentLabel = selectedType == 'sst' ? recent_sst[slider.value] : recent_chl[slider.value]

    $("#sliderLabel").html(currentLabel)
    getSelectedImage(selectedType, currentLabel)

    setTimeout(function() {
        if(slider.value != slider.max){
            slider.value = Number(slider.value)+1
            sliderPlay()
        }
    }, 1000);
}