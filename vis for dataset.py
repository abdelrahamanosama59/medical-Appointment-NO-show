import pandas as pd
import plotly.express as px
from dash import Dash , dcc , html , Input , Output

# Load and preprocess data
df = pd.read_csv('KaggleV2-May-2016.csv')

# Convert date columns to datetime
df['ScheduledDay'] = pd.to_datetime(df['ScheduledDay'])
df['AppointmentDay'] = pd.to_datetime(df['AppointmentDay'])

# Calculate waiting days
df['Duration'] = (df['AppointmentDay']- df['ScheduledDay']).dt.days

# Filter datasets for show-up and no-show
df_show = df[df['No-show'] == 'No']
df_noshow = df[df['No-show'] == 'Yes']

# Initialize Dash app
app = Dash(__name__)

# Layout with tabs
app.layout = html.Div([
    html.H1("Medical Appointment Analysis Dashboard"),
    dcc.Tabs([
        # Show-up Tab
        dcc.Tab(label='Show-up Cases', children=[
            html.H2("Analysis of Patients Who Attended Appointments"),
            
            # Figures
            html.H3("Visualizations"),
            dcc.Graph(
                id='show-Gender-hist',
                figure=px.histogram(df_show, x='Gender', nbins=30, title='Gender Distribution (Show-up)')
            ),
            dcc.Graph(
                id='show-age-hist',
                figure=px.histogram(df_show, x='Age', nbins=30, title='Age Distribution (Show-up)')
            ),
            dcc.Graph(
                id='show-duration-bar',
                figure=px.histogram(df_show, x='Duration', nbins=20, title='Waiting Days Distribution (Show-up)')
            ),
            dcc.Graph(
                id='show-scholarship-hist',
                figure=px.histogram(df_show , x = 'Scholarship' ,nbins = 20 , title='Schlorship Distribution (Show-up)' )
                
            ),dcc.Graph(
                id='show-alcoholism-hist',
                figure=px.histogram(df_show , x = 'Alcoholism' ,nbins = 20 , title='Alcoholism Distribution (Show-up)')
                
            ),dcc.Graph(
                id='show-diabetes-hist',
                figure=px.histogram(df_show , x = 'Diabetes' ,nbins = 20 , title='Diabetes Distribution (Show-up)')
                
            ),dcc.Graph(
                id='show-Hypertension-hist',
                figure=px.histogram(df_show , x = 'Hipertension' ,nbins = 20 , title='Hypertension Distribution (Show-up)')
                
            ),
            dcc.Graph(
                id='show-SMS-hist',
                figure=px.histogram(df_show , x = 'SMS_received' ,nbins = 20  ,title='SMS Distribution (Show-up)')
                
            ),
            dcc.Graph(
                id='show-neighbourhood-bar',
                figure=px.histogram(df_show, x='Neighbourhood', title='Top Neighbourhoods (Show-up)').update_xaxes(categoryorder='total descending')
            )
        ]),
        
        # No-show Tab
        dcc.Tab(label='No-show Cases', children=[
            html.H2("Analysis of Patients Who Missed Appointments"),
            
            # Figures
            html.H3("Visualizations"),
            dcc.Graph(
                id='noshow-age-hist',
                figure=px.histogram(df_noshow, x='Age', nbins=30, title='Age Distribution (No-show)')
            ),
            dcc.Graph(
                id='noshow-duration-bar',
                figure=px.histogram(df_noshow, x='Duration', nbins=20, title='Waiting Days Distribution (No-show)')
            ),
            dcc.Graph(
                id='noshow-scholarship-hist',
                figure=px.histogram(df_noshow , x = 'Scholarship' ,nbins = 20 , title='Schlorship Distribution (No-show)')
                
            ),dcc.Graph(
                id='noshow-alcoholism-hist',
                figure=px.histogram(df_noshow , x = 'Alcoholism' ,nbins = 20 , title='Alcoholism Distribution (No-show)')
                
            ),dcc.Graph(
                id='noshow-diabetes-hist',
                figure=px.histogram(df_noshow , x = 'Diabetes' ,nbins = 20 , title='Diabetes Distribution (No-show)')
                
            ),dcc.Graph(
                id='noshow-Hypertension-hist',
                figure=px.histogram(df_noshow , x = 'Hipertension' ,nbins = 20 , title='Hypertension Distribution (No-show)')
                
            ),
            dcc.Graph(
                id='noshow-SMS-hist',
                figure=px.histogram(df_noshow , x = 'SMS_received' ,nbins = 20 , title='SMS Distribution (No-show)')
                
            ),
            dcc.Graph(
                id='noshow-neighbourhood-bar',
                figure=px.histogram(df_noshow, x='Neighbourhood', title='Top Neighbourhoods (No-show)').update_xaxes(categoryorder='total descending')
            )
        ])
    ]),
    
])

# Run the app
if __name__ == '__main__':
    app.run(debug=True)
