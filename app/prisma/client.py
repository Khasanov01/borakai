from prisma import Prisma

#Prisma ORM
db=Prisma()

def get_prisma()->Prisma:
    return db