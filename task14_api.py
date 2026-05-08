import pandas as pd
from fastapi import FastAPI, UploadFile, File
from fastapi.responses import JSONResponse

from task9_quartiles import Task9Quartiles
from task10_outliers import Task10Outliers
from task11_dataframe import Task11DataFrame
from task12_report import Task12Report
from task13_plot import Task13Plot

app = FastAPI()


@app.post("/detect")
async def detect(file: UploadFile = File(...)):
    df = pd.read_csv(file.file)

    # 9
    t9 = Task9Quartiles("values.csv")
    values, Q1, Q3, IQR = t9.execute()

    # 10
    t10 = Task10Outliers(values, Q1, Q3, IQR)
    mask = t10.execute()

    # 11
    t11 = Task11DataFrame(df, mask)
    df = t11.execute()

    # 12
    t12 = Task12Report(mask)
    count, sample = t12.execute()

    # 13
    t13 = Task13Plot(df, mask)
    graph = t13.execute()

    return JSONResponse({
        "count_outliers": count,
        "indices_sample": sample,
        "graph": graph
    })