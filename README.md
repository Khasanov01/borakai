# Borakai Project

Develop AI Python Fullstack Borakai Project

# Introduction & Learning Path
- Design Pattern: Middleware, Decorator and Dependency Injection Pattern
- Environment Variable

- Prisma ORM and Database Connection
- Backnd Server four Sections

- Build router and Member Controller(MVC)
- Practice Router and member MVC

- Project standard integrations
- Create Member schema models(MVC)

- Develop Restaurant Signup process
- Develop Restaurant Login process

- Authentication, authorization and web server
- Build session authorization and verify authorization

- Integrate admin frontend source
- ...

## Project Run Sources


```

conda --version
conda env list

conda create --name borakai python=3.11.0
conda activate soil
conda deactivate

pip install -r requirements.txt
pip freeze > requirements.txt
```
- Migrate Prisma before running server
```
prisma generate  --schema=app/prisma/schema.prisma

for development
prisma migrate dev  --schema=app/prisma/schema.prisma

for production
prisma migrate deploy   --schema=app/prisma/schema.prisma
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