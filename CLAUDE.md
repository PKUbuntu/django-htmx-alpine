# Django + HTMX + Alpine.js - Global Rules for Context Engineering

This file contains the global rules and principles that apply to Django + HTMX + Alpine.js context engineering work. These rules define how to build modern, interactive web applications using Django as the backend, HTMX for dynamic HTML updates, and Alpine.js for lightweight reactive components.

## 🔄 Core Principles

### Django + HTMX + Alpine.js Workflow
- **Progressive Enhancement First** - Build core functionality without JavaScript, then enhance with HTMX and Alpine.js
- **Server-Side Rendering** - Leverage Django's powerful templating system as the primary rendering approach
- **Minimal JavaScript** - Use HTMX and Alpine.js only when needed, avoid custom JavaScript
- **Component-Based Design** - Organize templates and functionality into reusable components

### Research Methodology
- **Official Documentation First** - Always start with Django, HTMX, and Alpine.js official docs
- **Security Best Practices** - Follow Django's security guidelines rigorously
- **Performance Optimization** - Understand how HTMX requests and Alpine.js components affect performance
- **Accessibility Standards** - Ensure all enhancements maintain or improve accessibility

## 📚 Project Structure & Organization

### Django Project Structure
```
{project_name}/
├── manage.py
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
├── {project_name}/
│   ├── __init__.py
│   ├── settings/
│   │   ├── base.py
│   │   ├── development.py
│   │   └── production.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
├── apps/
│   ├── __init__.py
│   └── [individual apps]
├── templates/
│   ├── base.html
│   ├── components/
│   └── [app-specific templates]
├── static/
│   ├── css/
│   ├── js/
│   ├── images/
│   └── vendor/
├── media/
└── tests/
```

### App Organization
- **Functionality Grouping** - Each app should represent a distinct functional area
- **Template Organization** - Templates should be organized by app, with shared components in a common directory
- **Static Files** - Vendor libraries in [static/vendor/](file:///e:/workspace/context-coding/context-engineering-intro/use-cases/mcp-server/src/tools/register-tools.ts), custom assets in respective css/js directories

## 🧱 Code Structure & Modularity

### Django Patterns
- **Class-Based Views** - Prefer class-based views for complex functionality
- **Django Forms** - Use Django forms for all user input handling
- **Template Inheritance** - Use base templates with blocks for consistent layout
- **Custom Template Tags** - Create reusable template tags for common functionality

### HTMX Integration
- **Attribute-Driven** - Use HTMX attributes directly in templates
- **Partial Templates** - Design views to return full pages or partial content based on HTMX headers
- **Error Handling** - Handle form errors gracefully with HTMX
- **Loading States** - Implement visual feedback for HTMX requests

### Alpine.js Components
- **Scoped Functionality** - Use Alpine.js for complex client-side interactions only
- **Data Binding** - Leverage Alpine's reactive data binding for dynamic UI
- **Component Isolation** - Keep Alpine.js components self-contained
- **Initialization** - Ensure Alpine.js components initialize properly with HTMX updates

## ✅ Task Management

### Development Process
1. **Define Models** - Create Django models first
2. **Build Basic Views** - Implement basic Django views and templates
3. **Add HTMX Enhancements** - Layer on HTMX for dynamic updates
4. **Enhance with Alpine.js** - Add Alpine.js for complex interactions
5. **Test Thoroughly** - Verify functionality with and without JavaScript

### Progressive Enhancement
- **Core Functionality First** - Ensure all functionality works without JavaScript
- **HTMX Layer** - Add HTMX enhancements for improved UX
- **Alpine.js Layer** - Add Alpine.js for complex client-side interactions
- **Graceful Degradation** - Ensure functionality degrades gracefully if JavaScript is disabled

## 📎 Documentation Standards

### Code Documentation
- **Docstrings** - All views, models, and forms should have comprehensive docstrings
- **Template Comments** - Complex template logic should be commented
- **HTMX Attributes** - Non-obvious HTMX attributes should be commented
- **Alpine.js Components** - Alpine.js components should include usage documentation

### README Requirements
- **Setup Instructions** - Clear, step-by-step setup process
- **Environment Variables** - Document all required environment variables
- **Project Structure** - Explain the organization of the codebase
- **Development Workflow** - Describe how to develop and test the application

## 🔍 Research Standards

### Technology Deep Dive
- **Django Best Practices** - Understand Django's patterns and conventions
- **HTMX Capabilities** - Know HTMX's full feature set and limitations
- **Alpine.js Patterns** - Understand Alpine.js reactive programming model
- **Integration Points** - Research how these technologies work together

### Security Research
- **Django Security** - Follow Django's security recommendations
- **CSRF Protection** - Understand how CSRF works with HTMX
- **XSS Prevention** - Leverage Django's automatic escaping
- **Authentication** - Implement secure user authentication and authorization

## 🎯 Implementation Standards

### Django Implementation
- **Models** - Use appropriate field types and validation
- **Views** - Implement proper error handling and edge case management
- **Templates** - Use Django's template language effectively
- **Forms** - Implement comprehensive validation

### HTMX Implementation
- **Request Headers** - Handle HTMX-specific headers properly
- **Partial Responses** - Return appropriate content based on request type
- **Error Handling** - Display form errors properly with HTMX
- **Performance** - Minimize payload size for HTMX responses

### Alpine.js Implementation
- **Reactive Data** - Use Alpine's reactive data patterns
- **Event Handling** - Implement proper event handling
- **Component Lifecycle** - Understand Alpine.js initialization and cleanup
- **Interoperability** - Ensure Alpine.js works well with HTMX

## 🚫 Anti-Patterns to Always Avoid

- ❌ Don't write custom JavaScript when HTMX or Alpine.js can accomplish the task
- ❌ Don't break progressive enhancement - functionality should work without JavaScript
- ❌ Don't ignore Django's security features
- ❌ Don't create overly complex Alpine.js components
- ❌ Don't duplicate functionality between HTMX and Alpine.js
- ❌ Don't forget accessibility considerations
- ❌ Don't skip testing without JavaScript

## 🔧 Tool Usage Standards

### Development Tools
- **Django Debug Toolbar** - Use for performance and query optimization
- **Browser Dev Tools** - Monitor HTMX requests and Alpine.js behavior
- **Testing Tools** - Use Django's testing framework extensively
- **Code Quality Tools** - Implement linting and formatting tools

### Deployment Considerations
- **Static Files** - Optimize and serve static files efficiently
- **Database Queries** - Minimize and optimize database queries
- **Caching** - Implement appropriate caching strategies
- **Security** - Follow production security best practices

These global rules apply to all Django + HTMX + Alpine.js development work and should be followed consistently to ensure high-quality, maintainable, and secure web applications.