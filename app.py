from flask import Flask, render_template, request
import pandas as pd
import numpy as np
import matplotlib

matplotlib.use('Agg')

import matplotlib.pyplot as plt
import os

app = Flask(__name__, template_folder='.')
@app.route('/', methods=['GET', 'POST'])
def index():
    median = None
    mean = None
    graph = None

    if request.method == 'POST':
        uploaded_file = request.files['data.csv']

        if uploaded_file and uploaded_file.filename.endswith('.csv'):
            data_frame = pd.read_csv(
                uploaded_file,
                header = 4,
                names = (
                    'data',
                    'max_degree',
                    'max_degree2',
                    'max_degree3',
                    'average_degree',
                    'average_degree2',
                    'average_degree3'
                ),
                encoding = 'shift-jis'
            )

            data = data_frame['data'].astype(str)

            july_august_data = data_frame[
                data.str.contains(r'/7/|/8/', regex = True)
            ].copy()

            july_august_data['max_degree'] = pd.to_numeric(
                july_august_data['max_degree'],
                errors = 'coerce'
            )

            values = july_august_data['max_degree'].dropna()

            if not values.empty:
                fig, ax = plt.subplots()

                values.hist(bins = 20, ax = ax)

                ax.set_title('July and August Max Degree')
                ax.set_xlabel('Max Degree')
                ax.set_ylabel('Frequency')

                os.makedirs('static', exist_ok = True)

                graph = 'histgram.png'

                fig.savefig(
                    os.path.join('static', graph)
                )

                plt.close(fig)

                median = values.median()

                mean = np.mean(values)

    return render_template(
        'index.html',
        median = median,
        mean = mean,
        graph = graph
    )

if __name__ == '__main__':
    app.run(debug = True)