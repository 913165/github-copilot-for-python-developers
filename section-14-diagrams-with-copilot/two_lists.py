from diagrams import Diagram
from diagrams.aws.compute import EC2
from diagrams.aws.database import RDS
from diagrams.aws.storage import S3
from diagrams.onprem.client import Users

with Diagram("Two lists", filename="two_lists", show=False):
    users = Users("Users")
    web1 = EC2("Web server 1")
    web2 = EC2("Web server 2")
    db = RDS("Database")
    photos = S3("Photos")

    users >> [web1, web2]
    web1 >> [db, photos]
    web2 >> [db, photos]
