resource "azurerm_resource_group" "lunch" {
  name     = "${var.name}-rg"
  location = var.location
}

resource "azurerm_virtual_network" "lunch" {
  name                = "${var.name}-vnet"
  location            = azurerm_resource_group.lunch.location
  resource_group_name = azurerm_resource_group.lunch.name
  address_space       = ["10.0.0.0/16"]
}

resource "azurerm_subnet" "lunch" {
  name                 = "${var.name}-subnet"
  resource_group_name  = azurerm_resource_group.lunch.name
  virtual_network_name = azurerm_virtual_network.lunch.name
  address_prefixes     = ["10.0.1.0/24"]
}

resource "azurerm_public_ip" "lunch" {
  name                = "${var.name}-public-ip"
  location            = azurerm_resource_group.lunch.location
  resource_group_name = azurerm_resource_group.lunch.name
  allocation_method   = "Static"
  sku                 = "Standard"
}

resource "azurerm_network_security_group" "lunch" {
  name                = "${var.name}-nsg"
  location            = azurerm_resource_group.lunch.location
  resource_group_name = azurerm_resource_group.lunch.name

  security_rule {
    name                       = "allow-ssh"
    priority                   = 100
    direction                  = "Inbound"
    access                     = "Allow"
    protocol                   = "Tcp"
    source_port_range          = "*"
    destination_port_range     = "22"
    source_address_prefix      = var.my_ip
    destination_address_prefix = "*"
  }

  security_rule {
    name                       = "allow-http"
    priority                   = 110
    direction                  = "Inbound"
    access                     = "Allow"
    protocol                   = "Tcp"
    source_port_range          = "*"
    destination_port_range     = "80"
    source_address_prefix      = "*"
    destination_address_prefix = "*"
  }

  security_rule {
    name                       = "allow-https"
    priority                   = 120
    direction                  = "Inbound"
    access                     = "Allow"
    protocol                   = "Tcp"
    source_port_range          = "*"
    destination_port_range     = "443"
    source_address_prefix      = "*"
    destination_address_prefix = "*"
  }
}

resource "azurerm_network_interface" "lunch" {
  name                = "${var.name}-nic"
  location            = azurerm_resource_group.lunch.location
  resource_group_name = azurerm_resource_group.lunch.name

  ip_configuration {
    name                          = "internal"
    subnet_id                     = azurerm_subnet.lunch.id
    private_ip_address_allocation = "Dynamic"
    public_ip_address_id          = azurerm_public_ip.lunch.id
  }
}

resource "azurerm_network_interface_security_group_association" "lunch" {
  network_interface_id      = azurerm_network_interface.lunch.id
  network_security_group_id = azurerm_network_security_group.lunch.id
}
