function getTafiriMenu(){
    const customMenu = L.control({ position: 'topleft' });
    customMenu.onAdd = () => {
        const menuDiv = L.DomUtil.create('div', 'menu-wrapper');
        menuDiv.innerHTML =`
        <h1 class="nav-title"><b>UST21 | TAFIRI Viewer (demo)</b></h1>
        <nav class="nav-list">
            <ul>
                <li><a class="button-label" href="./index.html" id="Main_single">
                    <i class="bi bi-house-fill"></i><span>Main</span>
                </a></li>
                <li><a class="button-label" href="./page_compare_sst.html" id="Main_compare_sst">
                    <i class="bi bi-droplet-half"></i><span>SST</span>
                </a></li>
                <li><a class="button-label" href="./page_compare_chl.html" id="Main_compare_chl">
                    <i class="bi bi-leaf-fill"></i><span>Chl-a</span>
                </a></li>
                <li><a class="button-label" href="./page_one_day.html" id="Main_one_day">
                    <i class="bi bi-calendar3-event"></i><span>1 Day</span>
                </a></li>
                <li><a class="button-label" href="./page_time_slider.html" id="Main_time_slider">
                    <i class="bi bi-calendar3-week"></i><span>7 Days</span>
                </a></li>
                <li><a class="button-label" href="./page_chart.html" id="Main_chart">
                    <i class="bi bi-calendar3"></i><span>1 Month</span>
                </a></li>
            </ul>
        </nav>`
        // <div>
        //     <div class="overflow-hidden text-sm rounded-2xl border border-gray-200 bg-white p-3 my-2 hover:font-bold" id="Main_single">단일 이미지</div>
        //     <div class="overflow-hidden text-sm rounded-2xl border border-gray-200 bg-white p-3 my-2 hover:font-bold" id="Main_compare_sst">SST 비교</div>
        //     <div class="overflow-hidden text-sm rounded-2xl border border-gray-200 bg-white p-3 my-2 hover:font-bold" id="Main_compare_chl">Chl-A 비교</div>
        //     <div class="overflow-hidden text-sm rounded-2xl border border-gray-200 bg-white p-3 my-2 hover:font-bold" id="Main_one_day">동일 날짜 비교</div>
        //     <div class="overflow-hidden text-sm rounded-2xl border border-gray-200 bg-white p-3 my-2 hover:font-bold" id="Main_time_slider">7일 비교</div>
        //     <div class="overflow-hidden text-sm rounded-2xl border border-gray-200 bg-white p-3 my-2 hover:font-bold" id="Main_chart">월별 통계</div>
        // </div>
        return menuDiv
    }
    customMenu.addTo(map)

    let customContainer = customMenu.getContainer();
    L.DomEvent.disableClickPropagation(customContainer);
    L.DomEvent.disableScrollPropagation(customContainer);
}

$(document).ready(function () {
    let pathName = window.location.pathname;
    pathName = pathName.replace('/', '');
    console.log(pathName)

    if (pathName === "")
        document.getElementById("Main_single").className="button-label-active";
    else
        document.getElementById(pathName).className="button-label-active"
        // document.getElementById(pathName).classList.toggle('bg-gray-300');

    // $("#Main_single").click(function(){location.replace("Main_single")})
    // $("#Main_compare_sst").click(function(){location.replace("Main_compare_sst")})
    // $("#Main_compare_chl").click(function(){location.replace("Main_compare_chl")})
    // $("#Main_one_day").click(function(){location.replace("Main_one_day")})
    // $("#Main_time_slider").click(function(){location.replace("Main_time_slider")})
    // $("#Main_chart").click(function(){location.replace("Main_chart")})
})