variable "db_password" {
  type      = string
  sensitive = true
}

resource "azurerm_mysql_flexible_server" "lunch" {
  name                   = "emma-stone-${var.name}-db"
  resource_group_name    = azurerm_resource_group.lunch.name
  location               = azurerm_resource_group.lunch.location
  administrator_login    = "lunch_admin"
  administrator_password = var.db_password
  backup_retention_days  = 7
  sku_name               = "B_Standard_B1ms"
  version                = "8.4"

  lifecycle {
    prevent_destroy = true
  }
}

resource "azurerm_mysql_flexible_database" "lunch" {
  name                = "lunch"
  resource_group_name = azurerm_resource_group.lunch.name
  server_name         = azurerm_mysql_flexible_server.lunch.name
  charset             = "utf8mb4"
  collation           = "utf8mb4_0900_ai_ci"
}

resource "azurerm_mysql_flexible_server_firewall_rule" "lunch_vm" {
  name                = "allow-lunch-vm"
  resource_group_name = azurerm_resource_group.lunch.name
  server_name         = azurerm_mysql_flexible_server.lunch.name
  start_ip_address    = azurerm_public_ip.lunch.ip_address
  end_ip_address      = azurerm_public_ip.lunch.ip_address
}

output "mysql_server_address" {
  value = azurerm_mysql_flexible_server.lunch.fqdn
}
