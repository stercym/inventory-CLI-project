# Inventory CLI Project

## Overview
A Python CLI application for managing shop inventory. Shopkeepers can add, view, update, and delete products, as well as track stock and transactions. Uses SQLAlchemy ORM and Alembic for migrations.

## Installation

1. Clone the repository:
   git clone <your-repo-url>
   cd inventory-CLI-project
   

2. Install dependencies:
   pipenv install
   

3. Run database migrations:
   alembic upgrade head

## Usage

Start the CLI:
pipenv run python lib/cli.py

### Main Menu Workflow

1. List all users and their orders
2. Add a new user
3. Add a new product
4. Create a new order
5. Edit a product
6. Search for a product
7. Delete a product
8. Exit


## Dependencies

- SQLAlchemy
- Alembic
- Click
- Requests

## License
MIT