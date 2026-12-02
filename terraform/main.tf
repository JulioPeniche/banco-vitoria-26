terraform {
  required_providers {
    local = {
      source  = "hashicorp/local"
      version = "~> 2.5"
    }
  }
}

resource "local_file" "banco_vitoria_infra" {
  filename = "${path.module}/infraestrutura.txt"
  content  = "Banco Vitória/26 - Infraestrutura gerenciada pelo Terraform"
  file_permission = "0644"
  directory_permission = "0755"
}
