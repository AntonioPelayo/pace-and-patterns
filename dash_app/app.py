from __future__ import annotations

import dash
from dash import Dash, html

# Shared look from apelayo.com; dash_app/assets/style.css loads after it for overrides.
THEME_CSS = "https://apelayo.com/assets/css/theme.css"

app: Dash = Dash(
    __name__,
    use_pages=True,
    external_stylesheets=[THEME_CSS],
    pages_folder="pages",
    suppress_callback_exceptions=True,
)
server = app.server

app.layout = html.Div(
    [
        html.Nav([
            html.A("Home", href="/"),
            html.A("Project GitHub", href="https://github.com/AntonioPelayo/my-run-forecast", target="_blank"),
            html.A("Blog", href="/blog_home"),
            html.A("GPX Route Completion Time Predictor", href="/gpx_time_predictor"),
        ]),
        html.Main(dash.page_container),
    ],
)
