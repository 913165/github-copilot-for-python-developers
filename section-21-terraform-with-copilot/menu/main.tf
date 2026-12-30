terraform {
  required_providers {
    local = {
      source  = "hashicorp/local"
      version = "~> 2.9"
    }
  }
}

variable "dish" {
  type    = string
  default = "Tomato soup"
}

resource "local_file" "menu" {
  filename = "${path.module}/menu.txt"
  content  = "Lunch menu of the day: ${var.dish}\n"
}

resource "local_file" "opening_hours" {
  filename = "${path.module}/opening_hours.txt"
  content  = "Monday-Friday: 9:00-17:00\n"
}

output "menu_path" {
  value = local_file.menu.filename
}
