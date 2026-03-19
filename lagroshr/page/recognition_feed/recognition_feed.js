frappe.pages['recognition-feed'].on_page_load = function(wrapper) {

    let page = frappe.ui.make_app_page({
        parent: wrapper,
        title: 'Recognition Feed',
        single_column: true
    });

    let container = $('<div id="feed" style="padding:20px"></div>');
    container.appendTo(page.body);

    load_feed();
};

function load_feed(){

    frappe.call({
        method: "cfms_plus.api.get_recognition_feed",
        callback: function(r){

            let container = $("#feed");
            container.empty();

            r.message.forEach(function(rec){

                let card = `
                    <div class="card mb-3">
                        <div class="card-body">
                            <h4>${rec.recognition_title}</h4>
                            <p>${rec.achievement_description}</p>
                            <small>
                                👤 ${rec.recognized_employee}<br>
                                📅 ${rec.recognition_date}
                            </small>
                        </div>
                    </div>
                `;

                container.append(card);

            });

        }
    });

}
