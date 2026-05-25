module "database" {
  source       = "./modules/database"
  project_name = var.project_name
}

module "api" {
  source            = "./modules/api"
  project_name      = var.project_name
  courses_table     = module.database.courses_table_name
  enrollments_table = module.database.enrollments_table_name
  users_table       = module.database.users_table_name
}

module "frontend" {
  source       = "./modules/frontend"
  project_name = var.project_name
  api_url      = module.api.api_endpoint
  source_dir   = "${path.root}/frontend"
}
