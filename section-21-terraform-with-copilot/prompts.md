# Terraform with Copilot: Copilot prompts

Copy a prompt, and paste it into the Copilot chat. Copilot can answer a little differently each time.

## Lecture 1: Introduction

```text
1. Clicking or Terraform? (Ask mode):
What is Terraform, compared with clicking in the Azure portal? Three short points for a beginner. Do not change a file, and do not run anything.

2. Provider, resource, state (Ask mode):
Which three words of Terraform must a beginner know: provider, resource, state? One short sentence for each, with an everyday example. Do not change a file, and do not run anything.

3. The four commands (Ask mode):
What do terraform init, terraform plan, terraform apply and terraform destroy do? One short sentence for each. Do not change a file, and do not run anything.

Your turn:
Write down in words, what your app needs in the cloud.
```

## Lecture 2: Installing Terraform

```text
1. Install Terraform (Ask mode):
How do I install Terraform on Windows with winget, and how do I check it? Only the two commands. Do not change a file, and do not run anything.

2. The subscription (Ask mode):
terraform plan stops with: Error: `subscription_id` is a required provider property when performing a plan/apply operation. How do I give it with an environment variable in PowerShell, with the help of az account show? One line and one short sentence. Do not change a file, and do not run anything.

3. plan, validate and fmt (Ask mode):
What is the difference between terraform plan and terraform validate and terraform fmt? One line for each. Do not change a file, and do not run anything.

4. What never goes to GitHub (Agent mode):
Which lines belong into .gitignore for a Terraform project, for the folder .terraform, the state files and the tfvars files with secrets? Add them to the file.

Your turn:
Install Terraform, ask for the version, and install the plugin.

Save gitignore_example.txt in your project with the name .gitignore.

The finished program is gitignore_example.txt in this folder.
```

## Lecture 3: Your First Script

```text
1. The first file (Agent mode):
I want to learn Terraform without a cloud and without money. Write main.tf with the provider hashicorp/local version 2.9: it makes two text files, menu.txt with the lunch menu of the day, and opening_hours.txt. The dish is a variable dish with the default Tomato soup, and there is an output with the path of menu.txt. Short and simple for a beginner, no docstrings and no comments. Do not run it. Show the whole code in your answer.

2. Changed by hand (Ask mode). First type menu/menu.txt yourself:
Lunch menu of the day: Pizza for everybody!

Then ask:
I changed the text of menu.txt by hand in the editor. What does terraform plan say now, and why? Two short sentences. Do not change a file, and do not run anything.

3. The state file (Ask mode):
What is the file terraform.tfstate, and why must it never go to GitHub? Two short sentences. Do not change a file, and do not run anything.

Your turn:
A third file, with your favorite dessert. How many to add?

Go into the folder menu, then: terraform init, terraform plan, terraform apply. It costs nothing.

The finished program is menu/main.tf in this folder.
```

## Lecture 4: A Virtual Machine on Azure

```text
1. main.tf (Agent mode):
A small virtual machine on Azure with Terraform, provider hashicorp/azurerm version 4, for Ubuntu 24.04. First only the file main.tf with the terraform block, the provider with features, and the variables location (germanywestcentral), name (lunch) and my_ip, without a default for my_ip. Short and simple for a beginner, no docstrings and no comments. Do not run it. Show the whole code in your answer.

2. network.tf (Agent mode):
Next file, network.tf: the resource group lunch-rg, a virtual network 10.0.0.0/16, a subnet 10.0.1.0/24, a static public ip Standard, a network interface, and a network security group that lets in port 22 only from var.my_ip, and ports 80 and 443 from everywhere, connected to the network interface. Short and simple for a beginner, no docstrings and no comments. Do not run it. Show the whole code in your answer.

3. vm.tf (Agent mode):
Next file, vm.tf: azurerm_linux_virtual_machine lunch-vm with the size Standard_D2als_v6, user emma, only an ssh key from ~/.ssh/id_ed25519.pub, no password, a 30 GB disk, the image Ubuntu 24.04 from Canonical, and custom_data from the file cloud-init.yaml. The output is the ssh command with the public ip. Short and simple for a beginner, no docstrings and no comments. Do not run it. Show the whole code in your answer.

4. cloud-init.yaml (Agent mode):
cloud-init.yaml for my new Ubuntu server: update the package list, install git, docker.io and docker-compose-v2, start docker, and put the user emma into the group docker. Short and simple for a beginner, no docstrings and no comments. Do not run it. Show the whole code in your answer.

5. PlatformImageNotFound (Ask mode):
terraform apply stops with: PlatformImageNotFound: The platform image Canonical:0001-com-ubuntu-server-noble:24_04-lts:latest is not available. Which two lines in source_image_reference are wrong for Ubuntu 24.04, and how do I look for the right names with az? One short sentence, the two lines, and one command. Do not change a file, and do not run anything.

6. The repair (Agent mode):
The list of Azure shows offer ubuntu-24_04-lts and sku server for Canonical in Germany West Central. Correct only the source_image_reference block of my vm.tf. Short and simple for a beginner, no docstrings and no comments. Do not run it. Show the whole code in your answer.

Your turn:
Change the size, and only make a plan. Which sign do you see?

Azure costs money. At the end: terraform destroy
The file server/vm.tf already has the right names for Ubuntu 24.04 (the end of the lecture).
Before terraform plan, in PowerShell: $env:ARM_SUBSCRIPTION_ID = az account show --query id --output tsv
and: $env:TF_VAR_my_ip = (Invoke-RestMethod https://api.ipify.org)

The finished programs are server/main.tf, server/network.tf, server/vm.tf and server/cloud-init.yaml in this folder.
```

## Lecture 5: A Database on Azure

```text
1. Container or Azure? (Ask mode):
Which one is better for a small app, MySQL in a container on my own server, or Azure Database for MySQL? Three short points for a beginner. Do not change a file, and do not run anything.

2. database.tf (Agent mode):
A MySQL database on Azure with Terraform: database.tf with azurerm_mysql_flexible_server lunch-db, version 8.4, the small size B_Standard_B1ms, admin lunch_admin, the password from a variable db_password that is sensitive, 7 days of backup, one database lunch with utf8mb4, and a firewall rule that only lets in the public ip of my virtual machine. The output is the address of the server. Short and simple for a beginner, no docstrings and no comments. Do not run it. Show the whole code in your answer.

3. The password (Ask mode):
How do I give Terraform my db_password without writing it into a file? Show it for PowerShell. One line and one short sentence. Do not change a file, and do not run anything.

4. The name is already used (Ask mode):
terraform apply for my MySQL server on Azure stops with: ServerNameAlreadyExists: Specified server name is already used. Nobody in my account has this name. Why, and what do I change? Two short sentences. Do not change a file, and do not run anything.

5. The seat belt (Agent mode):
terraform destroy has deleted my database with all orders. How can I protect the database in Terraform against that? One short sentence and three lines of code. Short and simple for a beginner, no docstrings and no comments. Do not run it. Show the whole code in your answer.

Your turn:
Backup: from 7 to 14 days, and make a plan. A change, or destroy?

Change emma-stone in the name of the database server to your own name, because it must be unique in the whole world.
If you only want the server of lecture 4, take database.tf out of the folder first.

The finished program is server/database.tf in this folder.
```

## Lecture 6: Cleaning Up

```text
1. Really delete everything (Ask mode):
I have prevent_destroy on my database, and now I really want to delete everything with terraform destroy. What happens, and what do I do? Two short sentences. Do not change a file, and do not run anything.

2. What do I pay for? (Ask mode):
I pay every month for something on Azure, and I do not know what. Which az command lists all my resource groups, and what do I do with the ones I do not need? Two short sentences. Do not change a file, and do not run anything.

3. The laptop breaks (Ask mode):
In Terraform, my state file is on my laptop and the laptop breaks. What happens to my servers on Azure, and to Terraform? Two sentences. Do not change a file, and do not run anything.

4. The state for a team (Agent mode):
How do two people share the state of Terraform on Azure? Show the backend block for azurerm with resource group tfstate-rg, storage account emmatfstate, container tfstate and key lunch.tfstate. Short and simple for a beginner, no docstrings and no comments. Do not run it. Show the whole code in your answer.

5. Two people at the same time (Ask mode):
Two people run terraform apply at the same moment. What can happen, and what helps? Two short sentences for a beginner. Do not change a file, and do not run anything.

Your turn:
Look into your Azure account. Is there still something you don’t need?

server/backend_example.txt is the block for a team. Save it as server/backend.tf only when you have a storage account for it.
For terraform destroy, change prevent_destroy to false in server/database.tf first.

The finished program is server/backend_example.txt in this folder.
```
