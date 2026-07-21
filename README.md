# students_performanceanalysis
```tree
project_root/
│
├── config/
│   └── config.yaml
│
├── src/
│   ├── __init__.py
│   │
│   ├── components/
│   │   ├── __init__.py
│   │   ├── dataingestion.py
│   │   ├── datapreprocessing.py
│   │   └── modeltraining.py
│   │
│   ├── pipelines/
│   │   ├── __init__.py
│   │   ├── dataingestionpipeline.py
│   │   ├── datapreprocessingpipeline.py
│   │   └── modeltrainingpipeline.py
│   │
│   └── utils/
│       ├── __init__.py
│       ├── logger.py
│       └── exception.py
│
├── webapp/
│   ├── __init__.py
│   ├── app.py
│   └── templates/
│       └── index.html
│
├── setup.py
└── requirements.txt
```