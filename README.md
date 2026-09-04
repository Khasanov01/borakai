# Borakai Project

Develop AI Python Fullstack Borakai Project

# Introduction & Learning Path
- Design Pattern: Middleware, Decorator and Dependency Injection Pattern


## Project Run Sources

- Install conda and create virtual  environment

```

conda --version
conda env list

conda create --name borakai python=3.11.0
conda activate soil
conda deactivate

pip install -r requirements.txt
pip freeze > requirements.txt
```

- Install and Run Project

```
pip install fastapi[all]
pip freeze > requirements.txt
```

```
for Development:
fastapi dev app/main.py
fastapi dev app/main.py --port 5000

for development & production
uvicorn app.main:app --reload
```