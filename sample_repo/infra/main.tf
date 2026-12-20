resource "aws_eks_cluster" "fintech_cluster" {
  name     = "fintech-prod-eks"
  role_arn = "arn:aws:iam::123456789012:role/eks-role"
}

resource "aws_db_instance" "fintech_postgres" {
  identifier = "fintech-core-db"
  engine     = "postgres"
}
