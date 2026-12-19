from sqlalchemy import create_engine, Table, MetaData, Column, Integer, String ,Text

engine = create_engine("sqlite:///demo.db", echo = True)
#'postgresql+psycpg2://postgres:root@localhost:5432/dbname'

metadata = MetaData()

student = Table(
    "student_table",
    metadata,
    Column("id", Integer, primary_key= True),
    Column("name", String(150), nullable= False),
    Column("age", Integer, nullable= True),
    Column("email", String(150), unique=True, nullable=False),
    Column("alt_email", String(150), unique=True, nullable=True),
    Column("password", String(128), nullable=False),
    Column("confirm_password", String(128), nullable=False),
    Column("course", String(150), nullable=False),
    Column("fees", Integer, nullable=False)

)

metadata.create_all(bind=engine)