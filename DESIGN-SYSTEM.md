# Academy interface

The shared shell lives in templates/base.html. The sidebar collapses above 1100 px and opens as a drawer below that width. Use the search field or press / outside editable controls. Escape dismisses the drawer. Theme and desktop sidebar preference are local to the browser.

Use the slate surfaces, border and text variables in static/style.css. Buttons use blue, progress uses green and completion also has text. Use the system interface font and local monospace stack. The existing --green variable is the legacy name for the link color. Path cards use three columns, two at 1000 px and one at 760 px. The coverage table scrolls within its own region.

The workspace uses resizable file and source panes, a flexible findings pane and a separate mobile panel selector up to 960 px. Solution sections use anchor links for keyboard access and direct URLs. The editor uses CodeMirror compartments and MergeView. Diff markers use signs as well as color. Keep focus indicators visible.

The seven local technology SVGs come from Devicon 2.18.0. See [MIT attribution](docs/devicon.md). Other interface icons are from the bundled Lucide dependency. No remote font or icon requests are needed.
