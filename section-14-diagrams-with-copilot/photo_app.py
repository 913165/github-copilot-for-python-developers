from diagrams import Cluster, Diagram
from diagrams.aws.compute import EC2
from diagrams.aws.database import RDS
from diagrams.aws.network import ELB
from diagrams.aws.storage import S3
from diagrams.onprem.client import Users

with Diagram("Photo app", filename="photo_app", direction="LR", show=False):
    users = Users("Users")
    load_balancer = ELB("Load balancer")

    with Cluster("Web servers"):
        servers = [EC2("Web server 1"), EC2("Web server 2")]

    database = RDS("Database")
    photos = S3("Photos")

    users >> load_balancer >> servers
    servers >> database
    servers >> photos
