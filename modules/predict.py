# <YOUR_IMPORTS>
import json
import os
import glob
import dill
import pandas as pd

path = os.environ.get('PROJECT_PATH', '.')


def predict():
    # <YOUR_CODE>
    path_to_models = f'{path}/data/models'
    list_of_models = glob.glob(f'{path_to_models}/cars_pipe_*.pkl')
    latest_model_path = max(list_of_models, key=os.path.getctime)

    with open(latest_model_path, 'rb') as file:
        best_pipe = dill.load(file)

    path_to_test = f'{path}/data/test'
    test_files = glob.glob(f'{path_to_test}/*.json')

    list_of_predictions = []

    for file_path in test_files:
        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)

        if isinstance(data, dict):
            df_test = pd.DataFrame([data])
            # Если data - это список словарей (несколько строк)
        elif isinstance(data, list):
            df_test = pd.DataFrame(data)


        predictions = best_pipe.predict(df_test)

        predictions_df = pd.DataFrame(predictions, columns=['price_category_predicted'])
        list_of_predictions.append(predictions_df)

    combined_predictions_df = pd.concat(list_of_predictions, ignore_index=True)
    path_to_predictions = f'{path}/data/predictions'

    output_filename = f'{path_to_predictions}/final_predictions.csv'
    combined_predictions_df.to_csv(output_filename, index=False)




if __name__ == '__main__':
    predict()
