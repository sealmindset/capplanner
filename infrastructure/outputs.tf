output "resource_group_name" {
  value = azurerm_resource_group.main.name
}

output "backend_url" {
  value = "https://${azurerm_container_app.backend.ingress[0].fqdn}"
}

output "frontend_url" {
  value = "https://${azurerm_container_app.frontend.ingress[0].fqdn}"
}

output "postgres_fqdn" {
  value = azurerm_postgresql_flexible_server.main.fqdn
}

output "redis_hostname" {
  value = azurerm_redis_cache.main.hostname
}

output "key_vault_name" {
  value = azurerm_key_vault.main.name
}

output "openai_endpoint" {
  value = azurerm_cognitive_account.openai.endpoint
}
