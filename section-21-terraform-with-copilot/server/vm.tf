resource "azurerm_linux_virtual_machine" "lunch" {
  name                            = "${var.name}-vm"
  resource_group_name             = azurerm_resource_group.lunch.name
  location                        = azurerm_resource_group.lunch.location
  size                            = "Standard_D2als_v6"
  admin_username                  = "emma"
  disable_password_authentication = true
  network_interface_ids           = [azurerm_network_interface.lunch.id]
  custom_data                     = filebase64("${path.module}/cloud-init.yaml")

  admin_ssh_key {
    username   = "emma"
    public_key = file(pathexpand("~/.ssh/id_ed25519.pub"))
  }

  os_disk {
    caching              = "ReadWrite"
    storage_account_type = "Standard_LRS"
    disk_size_gb         = 30
  }

  source_image_reference {
    publisher = "Canonical"
    offer     = "ubuntu-24_04-lts"
    sku       = "server"
    version   = "latest"
  }
}

output "ssh_command" {
  value = "ssh emma@${azurerm_public_ip.lunch.ip_address}"
}
