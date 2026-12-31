# Section 21: Terraform with Copilot

The files are for Terraform. In the folder menu, everything stays on your computer. In the folder server, Azure costs money: at the end, `terraform destroy`.

| Lecture | Programs |
|---|---|
| 1. Introduction | - |
| 2. Installing Terraform | [`gitignore_example.txt`](gitignore_example.txt) |
| 3. Your First Script | [`menu/main.tf`](menu/main.tf) |
| 4. A Virtual Machine on Azure | [`server/cloud-init.yaml`](server/cloud-init.yaml), [`server/main.tf`](server/main.tf), [`server/network.tf`](server/network.tf), [`server/vm.tf`](server/vm.tf) |
| 5. A Database on Azure | [`server/database.tf`](server/database.tf) |
| 6. Cleaning Up | [`server/backend_example.txt`](server/backend_example.txt) |

All Copilot prompts of this section: [prompts.md](prompts.md)

## When Azure says no

- **"The selected region is currently not accepting new customers"**: take another region in `server/main.tf`, for example `germanywestcentral`.
- **"AllocationFailed"**, **"SkuNotAvailable"** or a quota error: this size is not free in your region, or your account may not use it. The command `az vm list-skus --location germanywestcentral --size Standard_D2 --output table` shows the sizes. Change `size` in `server/vm.tf`, and apply again.
- **"already exists"** after a failed apply: delete the half-finished machine with `az vm delete --resource-group lunch-rg --name lunch-vm`, and apply again.
- **"ServerNameAlreadyExists"**: put your own name into `server/database.tf`. It must be unique in the whole world.

## The app and the new database

In the `compose.yaml` of section 20, change the line `DATABASE_URL`:

```yaml
DATABASE_URL: mysql+mysqlconnector://lunch_admin:${DB_PASSWORD:?Set DB_PASSWORD}@emma-stone-lunch-db.mysql.database.azure.com:3306/lunch
```

The user is `lunch_admin` now, the address is the output `mysql_server_address`, and `DB_PASSWORD` in the file `.env` is the password of the new database.
