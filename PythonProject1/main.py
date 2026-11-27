
from dash import Dash, html, dcc, Input, Output
import dash_bootstrap_components as dbc

app = Dash(__name__, external_stylesheets=[dbc.themes.SOLAR])

server = app.server

app.layout = dbc.Container([
    dcc.Input(
        id='my_input',
        value='Type Text here now',
        type='text'
    ),

    dcc.Markdown(children='', id='my_output')
])

# Callback to build interactions
@app.callback(
    Output(component_id='my_output', component_property='children'),
    Input(component_id='my_input', component_property='value')
)
def update_text(el_texto):
    return el_texto


if __name__ == '__main__':
    app.run(debug=True)