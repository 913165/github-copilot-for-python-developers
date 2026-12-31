terraform {
  required_providers {
    azurerm = {
      source  = "hashicorp/azurerm"
      version = "~> 4.0"
    }
  }
}

provider "azurerm" {
  features {}
}

variable "location" {
  type    = string
  default = "germanywestcentral"
}

variable "name" {
  type    = string
  default = "lunch"
}

variable "my_ip" {
  type = string
}
