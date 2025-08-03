# Django + HTMX + Alpine.js - Context Engineering Template

This template provides a complete foundation for building modern, interactive web applications using Django as the backend, HTMX for dynamic HTML updates, and Alpine.js for lightweight reactive components.

## 🚀 Quick Start

```bash
# 1. Copy the template to your project directory
python copy_template.py ../my-django-htmx-project

# 2. Navigate to your new project
cd ../my-django-htmx-project

# 3. Create and activate a virtual environment
python -m venv venv
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# 4. Install dependencies
pip install -r requirements.txt

# 5. Set up environment variables
# Copy .env.example to .env and fill in your values

# 6. Run migrations
python manage.py migrate

# 7. Start the development server
python manage.py runserver
```

## 📋 PRP Framework Workflow

This template follows the Context Engineering PRP (Prompt Request Document) framework:

### 1. Define Requirements
Create a detailed feature request in `PRPs/INITIAL.md` describing what you want to build.

### 2. Generate Implementation PRP
```bash
/generate-django-htmx-prp PRPs/INITIAL.md
```
This creates a comprehensive implementation plan based on your requirements.

### 3. Execute the PRP
```bash
/execute-django-htmx-prp PRPs/your-feature-prp.md
```
This implements your feature according to the plan.

## 📁 Template Structure

```
django-htmx-alpine/
├── CLAUDE.md                          # Global rules and best practices
├── .claude/commands/
│   ├── generate-django-htmx-prp.md   # PRP generation command
│   └── execute-django-htmx-prp.md    # PRP execution command
├── PRPs/
│   ├── templates/
│   │   └── prp_django_htmx_alpine_base.md  # Base PRP template
│   └── INITIAL.md                     # Feature request template
├── examples/                          # Example implementations
├── copy_template.py                   # Template deployment script
└── README.md                          # This file
```

## 🎯 What You Can Build

This template is optimized for building:

- **Content Management Systems** - Blogs, news sites, documentation portals
- **Business Applications** - CRM, ERP, project management tools
- **E-commerce Interfaces** - Product catalogs, shopping carts, dashboards
- **Data Visualization** - Reports, analytics dashboards, data exploration tools
- **Social Platforms** - Forums, comment systems, messaging applications
- **Productivity Tools** - Task managers, calendars, collaboration tools

## 📚 Key Features

### Django Backend
- Well-organized project structure with apps separation
- Class-based views for maintainable code
- Django forms with built-in validation
- Security best practices (CSRF, XSS, SQL injection protection)
- Custom user models and authentication
- Admin interface customization

### HTMX Integration
- Dynamic UI updates without writing JavaScript
- Form submissions with instant feedback
- Partial page updates for better performance
- Loading states and indicators
- Progressive enhancement (works with/without JavaScript)

### Alpine.js Components
- Reactive components for complex interactions
- Client-side state management
- Event handling and data binding
- Lightweight alternative to heavy JavaScript frameworks

### Developer Experience
- Comprehensive testing suite
- Environment-based settings management
- Static files organization
- Deployment-ready configuration
- Detailed documentation

## 🔍 Examples Included

This template includes patterns for:

1. **Dynamic Forms** - HTMX-powered form submissions with real-time validation
2. **Interactive Tables** - Sorting, filtering, and pagination without page reloads
3. **Modal Dialogs** - Alpine.js-powered modal windows
4. **Real-time Search** - Debounced search functionality with HTMX
5. **Dynamic UI Components** - Interactive elements powered by Alpine.js
6. **CRUD Operations** - Complete create, read, update, delete workflows
7. **User Authentication** - Login, registration, and password management
8. **Data Visualization** - Interactive charts and data displays

## 📖 Documentation References

- [Django Documentation](https://docs.djangoproject.com/) - Official Django documentation
- [HTMX Documentation](https://htmx.org/) - Official HTMX documentation
- [Alpine.js Documentation](https://alpinejs.dev/) - Official Alpine.js documentation
- [Django Security Best Practices](https://docs.djangoproject.com/en/stable/topics/security/) - Security guidelines
- [Django Testing](https://docs.djangoproject.com/en/stable/topics/testing/) - Testing framework

## 🚫 Common Gotchas

1. **CSRF Tokens with HTMX** - Always include `{% csrf_token %}` in HTMX forms
2. **Alpine.js Initialization** - Use HTMX events to initialize Alpine.js on new content
3. **Form Errors with HTMX** - Return error templates for HTMX form submissions
4. **Browser History** - Use `hx-push-url` for proper navigation
5. **JavaScript Dependencies** - Ensure HTMX and Alpine.js are loaded properly
6. **Progressive Enhancement** - Always test functionality with JavaScript disabled

## 🛠 Development Workflow

1. **Define Models** - Create Django models first in `apps/*/models.py`
2. **Build Basic Views** - Implement views and templates without HTMX/Alpine.js
3. **Add HTMX Enhancements** - Layer on HTMX for dynamic updates
4. **Enhance with Alpine.js** - Add Alpine.js for complex interactions
5. **Test Thoroughly** - Verify functionality with and without JavaScript
6. **Document Features** - Update README with new functionality

## 🧪 Testing

The template includes a comprehensive testing suite:

- Unit tests for models and forms
- Integration tests for views
- HTMX interaction tests
- Security tests
- Performance benchmarks

Run tests with:
```bash
python manage.py test
```

## 🚀 Deployment

The template includes production-ready configuration:

- Environment-based settings management
- Static files optimization
- Security headers configuration
- Database configuration examples
- Deployment checklist

## 🤝 Contributing

To contribute to this template:

1. Follow the PRP framework for enhancements
2. Maintain progressive enhancement principles
3. Ensure security best practices
4. Include comprehensive testing
5. Update documentation as needed

## 📄 License

This template is provided as part of the Context Engineering framework and follows the same licensing as the main project.