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

        // ace editor example
        // <li><a class="button-label" href="./page_gee.html" id="Main_gee">
        //     <i class="bi bi-calendar3"></i><span>gee</span>
        // </a></li>
        return menuDiv
    }
    customMenu.addTo(map)

    let customContainer = customMenu.getContainer();
    L.DomEvent.disableClickPropagation(customContainer);
    L.DomEvent.disableScrollPropagation(customContainer);
}

$(document).ready(function () {
})