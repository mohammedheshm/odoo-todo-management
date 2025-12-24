# Odoo Todo Management Module

## Overview
A **Task Management System** for Odoo to manage tasks efficiently with workflows, automated actions, wizards, and RESTful API.  
Designed to demonstrate **advanced Odoo development practices**.

---

## Features

### Models & Relationships
- `todo` model with relationships to users  
- **Computed fields** with `@api.depends`  
- **Onchange decorators** to update related fields dynamically  
- State field for **task workflow**  
- Sequence field for automatic numbering  

### Views & Menus
- Custom **menus** and **submenus**  
- Smart buttons for related tasks and actions  
- **Web ribbons** for better UI experience  
- Custom **buttons** to trigger wizards and server actions  

### Inheritance & Customization
- Model and XML inheritance for extending functionality  
- **Update restrictions**: prevent editing of tasks in certain states  

### Actions & Automations
- **Server actions** to trigger custom logic  
- **Automated actions** to handle recurring tasks  

### Wizards
- Wizard for assigning tasks to users and batch operations  

### Reports
- Custom QWeb reports for task summaries  

### Security & Access
- Record rules, field-level access rights  
- Translation-ready for multi-language environments  

### API
- RESTful JSON API endpoints (CRUD) for tasks:
  - `GET /api/tasks` - List tasks  
  - `POST /api/tasks` - Create task  
  - `GET /api/tasks/<id>` - Get task details  
  - `PUT /api/tasks/<id>` - Update task  
  - `DELETE /api/tasks/<id>` - Delete task  

### Testing
- Unit tests for models, API endpoints, and workflow validations  

---

## Installation
1. Place the module in your Odoo `custom_addons` directory  
2. Update `addons_path` in `odoo.conf` to include `custom_addons`  
3. Restart Odoo server  
4. Activate developer mode and install the module from Apps  

---

## Notes
- All API endpoints use `http type` controllers with JSON responses  
- Proper error handling and validation included  
- Professional GitHub workflow with SSH push/pull
