odoo.define('bold_report_integration.client_action', function (require) {
    "use strict";

    const AbstractAction = require('web.AbstractAction');
    const core = require('web.core');

    const CustomReport = AbstractAction.extend({
        start: function () {
            const self = this;
            this.$el.empty();

            return this._rpc({ route: '/custom/sales/report', params: {} })
            .then(function (result) {
                self.$el.html(result.html);

                const serverSettings = result.settings || {};

                // If no groups at all → show empty state
                if (!result.groups || result.groups.length === 0) {
                    self.$el.html(`
                        <div style="text-align:center; padding: 30px;">
                            <h3>No Bold Report Integration Available</h3>
                            <p>You don't have permission to view any reports.</p>
                        </div>
                    `); 
                }

                // Toggle group open/close with smooth accordion
                self.$('.br-group-toggle').on('click', function (ev) {
                    ev.preventDefault();
                    const gid = $(this).data('group-id');
                    const $content = self.$('.br-group-content[data-group-id="' + gid + '"]');
                    const $arrow = $(this).find('span');

                    // Close all other groups
                    self.$('.br-group-content').not($content).slideUp(200);
                    self.$('.br-group-toggle span').not($arrow).removeClass('br-rotated');

                    // Toggle the clicked one
                    $content.slideToggle(200);
                    $arrow.toggleClass('br-rotated');
                });

                // Clicking a report loads preview + highlight
                self.$('.br-report-item').on('click', function (ev) {
                    ev.preventDefault();
                    const fullUrl = $(this).data('url') || '';

                    // Remove previous selection
                    self.$('.br-report-item').removeClass('selected');
                    $(this).addClass('selected');

                    // Update URL link
                    const $link = self.$('#reportUrlLink');
                    $link.text(fullUrl).attr('href', fullUrl);

                    // Show report in BoldReportViewer
                    if (fullUrl && serverSettings.report_server_url) { 
                        $("#main_server_report_viewer_backend").boldReportViewer({
                            reportServerUrl: serverSettings.report_server_url,
                            reportServiceUrl: serverSettings.report_service_url,
                            reportPath: fullUrl,
                            serviceAuthorizationToken: serverSettings.report_server_token,
                            printMode: false,
                            zoomFactor: 1.25, 
                            renderMode: "SVG", 
                            enableViewState: false,
                            toolbarSettings: {
                                items: ej.ReportViewer.ToolbarItems.All,
                                showSaveView: true,
                                showViewList: true 
                            },
                            reportLoaded: function () {

                                const viewerContainer = document.getElementById("main_server_report_viewer_backend");

                                const observer = new MutationObserver(() => {

                                    // ✅ Fix aria-hidden
                                    $(viewerContainer).find("svg g[aria-hidden='true']").attr("aria-hidden", "false");

                                    // ✅ Fix vertical alignment for table cells
                                    $(viewerContainer).find("td").each(function () {
                                        const currentStyle = $(this).attr("style") || "";
                                        if (!currentStyle.includes("vertical-align")) {
                                            $(this).attr("style", currentStyle + "; vertical-align: middle !important;");
                                        }
                                    }); 

                                });
                                observer.observe(viewerContainer, { childList: true, subtree: true });
                            }

                        }); 
                    }


                    });

                // Auto-open first visible group and select first report
                const $firstGroup = self.$('.br-group:visible').first();
                if ($firstGroup.length) {
                    const gid = $firstGroup.data('group-id');
                    self.$('.br-group-content[data-group-id="' + gid + '"]').show();
                    $firstGroup.find('span').addClass('br-rotated');
                    const $firstItem = $firstGroup.find('.br-report-item').first();
                    if ($firstItem.length) {
                        $firstItem.trigger('click');
                    }
                }

            }).then(this._super.bind(this));
        },
    });

    core.action_registry.add('custom_sales_report_action', CustomReport);
    return CustomReport;
}); 