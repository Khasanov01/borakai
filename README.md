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
- SPA login & signup api and EJS Frontend Standards
- create prisma product schema model(MVC)
- Build product MVC and develop create_new_product api
- Product: develop update_chosen_product api
- Product: develop get_all_products api
- User: develop get_users api
- User: develop update-chosen_user api
- Integrate admin frontend source

- EJS: develop login page business logic
- EJS: develop signup page business logic
- EJS: develop product page business logic
- EJS: develop users page business logic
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