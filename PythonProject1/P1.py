from dash import Dash,html,dcc,Input,Output
import plotly.express as px
df = px.data.iris()
app = Dash(__name__)

app.layout = html.Div([
    html.H1("Iris Flower Analysis  Dashboard"),

    html.Label("Select Flower Species"),
    dcc.Dropdown(
        id = "species_dropdown",
        options=[
            {"label": "Setosa","value": "setosa"},
            {"label": "Versicolor","value": "versicolor"},
            {"label": "Virginica","value": "virginica"}
        ],
        value="setosa",
        clearable = False,
    ),

    dcc.Graph(id = "iris_graph")

])
@app.callback(
    Output("iris_graph", "figure"),
    Input("species_dropdown", "value")
)
