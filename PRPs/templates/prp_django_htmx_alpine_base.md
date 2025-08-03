---
name: "Django HTMX Alpine.js PRP Base"
description: "Base PRP template for Django + HTMX + Alpine.js web applications"
---

## Purpose

Template optimized for AI agents to generate Django + HTMX + Alpine.js web applications with modern, interactive user interfaces that follow best practices for security, performance, and maintainability.

## Core Principles

1. **Progressive Enhancement**: Core functionality works without JavaScript, enhanced with HTMX and Alpine.js
2. **Server-Side First**: Leverage Django's powerful backend capabilities as the primary approach
3. **Minimal JavaScript**: Use HTMX and Alpine.js only when needed, avoid custom JavaScript
4. **Security Focus**: Implement Django's security features rigorously
5. **Performance Optimization**: Optimize for fast loading and responsive interactions

---

## Goal

Generate a complete Django + HTMX + Alpine.js web application that includes:

- Well-structured Django project with best practices
- HTMX-powered dynamic UI updates
- Alpine.js components for complex interactions
- Responsive design that works on all devices
- Comprehensive security implementation
- Testing suite for all functionality
- Deployment-ready configuration

## Why

- **Modern Web Development**: Create interactive web applications without heavy JavaScript frameworks
- **Developer Productivity**: Leverage Django's "batteries-included" approach with HTMX/Alpine.js enhancements
- **Performance**: Fast-loading pages with targeted updates via HTMX
- **Accessibility**: Progressive enhancement ensures functionality for all users
- **Maintainability**: Minimal custom JavaScript reduces complexity and bugs

## What

### Application Components

**Complete Directory Structure:**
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

**Technology Integration:**
- Django backend with class-based views and forms
- HTMX for dynamic HTML updates without writing JavaScript
- Alpine.js for reactive components when HTMX isn't sufficient
- Responsive CSS framework (Bootstrap or Tailwind CSS)
- Security best practices for Django web applications
- Testing suite with unit and integration tests

**Context Engineering Adaptation:**
- Progressive enhancement patterns for modern web apps
- Django-specific research processes and documentation
- HTMX and Alpine.js integration strategies
- Security and performance validation loops

### Success Criteria

- [ ] Complete Django project structure generated
- [ ] HTMX-powered dynamic UI elements working
- [ ] Alpine.js components for complex interactions
- [ ] Responsive design working on all device sizes
- [ ] Security best practices implemented
- [ ] Testing suite covering all functionality
- [ ] Deployment-ready configuration
- [ ] Comprehensive documentation in README
- [ ] Example application demonstrating core concepts

## All Needed Context

### Documentation & References (MUST READ)

```yaml
# DJANGO FOUNDATION - Core framework understanding
- url: https://docs.djangoproject.com/
  why: Official Django documentation for all core concepts
  content: Models, views, templates, forms, security, deployment

- url: https://docs.djangoproject.com/en/stable/topics/security/
  why: Django security best practices
  content: CSRF protection, XSS prevention, SQL injection, clickjacking

- url: https://docs.djangoproject.com/en/stable/topics/testing/
  why: Django testing framework
  content: Unit tests, integration tests, test client

- url: https://docs.djangoproject.com/en/stable/ref/templates/
  why: Django templating language
  content: Template inheritance, tags, filters, context processors

# HTMX INTEGRATION - Dynamic HTML updates
- url: https://htmx.org/
  why: Official HTMX documentation
  content: Core concepts, attributes, examples

- url: https://htmx.org/examples/
  why: HTMX usage patterns
  content: Real-world examples of HTMX in action

- url: https://htmx.org/essays/
  why: HTMX best practices and philosophy
  content: Progressive enhancement, architecture patterns

# ALPINE.JS INTEGRATION - Reactive JavaScript components
- url: https://alpinejs.dev/
  why: Official Alpine.js documentation
  content: Directives, reactivity, lifecycle, events

- url: https://alpinejs.dev/start-here
  why: Alpine.js getting started guide
  content: Core concepts and basic usage

- url: https://alpinejs.dev/advanced
  why: Advanced Alpine.js patterns
  content: Closures, data flow, component communication

# CONTEXT ENGINEERING FOUNDATION - Base framework to adapt
- file: ../../../README.md
  why: Core context engineering principles and workflow

- file: ../../../.claude/commands/generate-prp.md
  why: Base PRP generation patterns to specialize

- file: ../../../.claude/commands/execute-prp.md  
  why: Base PRP execution patterns to adapt

- file: ../../../PRPs/templates/prp_base.md
  why: Base PRP template structure to specialize

# DJANGO + HTMX EXAMPLES - Reference implementations
- url: https://github.com/topics/django-htmx
  why: Real-world Django + HTMX projects
  content: Implementation patterns and best practices

- url: https://examples.htmx.org/
  why: HTMX examples that can be adapted to Django
  content: UI patterns and interaction designs
```

### Django + HTMX + Alpine.js Framework Analysis

```typescript
// Django HTMX Alpine.js Architecture Patterns
interface DjangoHTMXAlpinePatterns {
  // Core Django patterns
  django_patterns: {
    project_structure: ["apps_organization", "settings_management", "url_configuration"];
    views: ["class_based_views", "function_based_views", "generic_views"];
    templates: ["template_inheritance", "custom_tags", "context_processors"];
    forms: ["model_forms", "form_validation", "csrf_protection"];
  };
  
  // HTMX integration patterns
  htmx_patterns: {
    requests: ["hx_get", "hx_post", "hx_put", "hx_delete"];
    targets: ["hx_target", "hx_swap", "hx_trigger"];
    indicators: ["hx_indicator", "loading_states"];
    enhancements: ["progressive_enhancement", "graceful_degradation"];
  };
  
  // Alpine.js component patterns
  alpine_patterns: {
    components: ["data_reactivity", "event_handling", "lifecycle"];
    directives: ["x_data", "x_bind", "x_on", "x_show", "x_if"];
    integration: ["htmx_alpine_interop", "component_initialization"];
  };
  
  // Security patterns
  security_patterns: {
    django_security: ["csrf_protection", "xss_prevention", "sql_injection"];
    htmx_security: ["request_validation", "header_verification"];
    alpine_security: ["data_binding_safety", "event_sanitization"];
  };
}
```

### Development Workflow Analysis

```yaml
# Django + HTMX + Alpine.js Development Patterns
project_structure:
  base_pattern: |
    myproject/
    ├── manage.py
    ├── requirements.txt
    ├── .env.example
    ├── myproject/
    │   ├── settings/
    │   ├── urls.py
    │   └── wsgi.py
    ├── apps/
    ├── templates/
    ├── static/
    └── media/

  app_pattern: |
    apps/
    ├── blog/
    │   ├── models.py
    │   ├── views.py
    │   ├── urls.py
    │   ├── forms.py
    │   ├── templates/blog/
    │   └── tests.py
    └── accounts/
        ├── models.py
        ├── views.py
        ├── urls.py
        ├── forms.py
        ├── templates/accounts/
        └── tests.py

template_organization:
  base_templates: ["base.html", "base_with_htmx.html"]
  components: ["nav.html", "messages.html", "forms.html"]
  app_templates: ["app-specific templates in app directories"]

static_files:
  vendor: ["htmx.min.js", "alpine.min.js"]
  css: ["base.css", "components.css"]
  js: ["htmx_config.js", "alpine_config.js"]
```

### Security and Best Practices

```typescript
// Security patterns for Django + HTMX + Alpine.js
interface DjangoHTMXAlpineSecurity {
  // Django security
  django_security: {
    csrf: "Always use Django's CSRF protection with HTMX forms";
    xss: "Leverage Django's automatic HTML escaping";
    sql_injection: "Use Django ORM to prevent SQL injection";
    authentication: "Implement secure user authentication and session management";
  };
  
  // HTMX security
  htmx_security: {
    headers: "Validate HTMX-specific headers in views";
    endpoints: "Protect HTMX endpoints the same as regular views";
    payloads: "Validate and sanitize all HTMX request data";
  };
  
  // Alpine.js security
  alpine_security: {
    data_binding: "Be cautious with data binding to user-provided content";
    event_handlers: "Sanitize data in event handlers";
    initialization: "Ensure Alpine.js components initialize securely";
  };
  
  // General security
  general_security: {
    environment: "Use environment variables for secrets";
    headers: "Implement security headers (CSP, etc.)";
    validation: "Validate all user input on the server";
    testing: "Include security tests in the test suite";
  };
}
```

### Common Gotchas and Edge Cases

```yaml
# Django + HTMX + Alpine.js gotchas
common_gotchas:
  csrf_handling:
    issue: "HTMX requests need CSRF tokens"
    solution: "Include CSRF tokens in HTMX requests"
    validation: "Test forms with HTMX submissions"
  
  alpine_initialization:
    issue: "Alpine.js components don't initialize on HTMX-swapped content"
    solution: "Use HTMX events to initialize Alpine.js on new content"
    validation: "Verify Alpine.js functionality after HTMX updates"
  
  form_errors:
    issue: "Form errors don't display properly with HTMX"
    solution: "Return error templates for HTMX requests"
    validation: "Test form validation with invalid data"
  
  browser_history:
    issue: "Browser back button doesn't work as expected with HTMX"
    solution: "Use hx-push-url for proper history management"
    validation: "Test navigation and browser buttons"

  javascript_dependencies:
    issue: "HTMX and Alpine.js need to be properly loaded"
    solution: "Include libraries in base template"
    validation: "Verify HTMX and Alpine.js functionality"
```

## Implementation Blueprint

### Technology Research Phase

**CRITICAL: Web search extensively before any implementation. This is essential for success.**

Conduct comprehensive analysis of the Django + HTMX + Alpine.js stack using web research:

```yaml
Research Task 1 - Core Framework Analysis (WEB SEARCH REQUIRED):
  WEB SEARCH and STUDY official documentation thoroughly:
    - Django models, views, templates, and forms
    - HTMX attributes and request handling
    - Alpine.js directives and reactivity system
    - Integration patterns between all three technologies

Research Task 2 - Development Workflow Analysis (WEB SEARCH REQUIRED):
  WEB SEARCH and ANALYZE development patterns:
    - Django project structure best practices
    - HTMX implementation patterns for common UI interactions
    - Alpine.js component design patterns
    - Testing strategies for Django + HTMX + Alpine.js applications

Research Task 3 - Best Practices Investigation (WEB SEARCH REQUIRED):
  WEB SEARCH and RESEARCH established patterns:
    - Django security best practices
    - Performance optimization techniques
    - Accessibility considerations
    - Deployment strategies

Research Task 4 - Template Package Structure Planning:
  PLAN how to create Django + HTMX + Alpine.js application:
    - Project structure and organization
    - Integration points between technologies
    - Common patterns and components to include
    - Testing and validation approaches
```

### Application Generation

Create complete Django + HTMX + Alpine.js web application based on web research findings:

```yaml
Generation Task 1 - Create Django Project Structure:
  CREATE complete Django project structure:
    - Settings package with development/production configurations
    - Apps directory for functionality organization
    - Templates directory with base templates and components
    - Static files directory with vendor libraries
    - Media directory for user uploads
    - Tests directory for test suite

Generation Task 2 - Implement Core Django Functionality:
  CREATE Django models, views, and forms:
    - Example models demonstrating relationships
    - Class-based views for CRUD operations
    - Django forms with validation
    - URL configurations for all views

Generation Task 3 - Add HTMX Enhancements:
  IMPLEMENT HTMX-powered interactions:
    - Dynamic form submissions
    - Partial page updates
    - Loading states and indicators
    - Error handling for HTMX requests

Generation Task 4 - Enhance with Alpine.js:
  CREATE Alpine.js components for complex interactions:
    - Interactive UI components
    - Client-side state management
    - Event handling and data binding
    - Integration with HTMX updates

Generation Task 5 - Implement Security Best Practices:
  ADD security measures throughout the application:
    - CSRF protection for all forms
    - Proper authentication and authorization
    - Input validation and sanitization
    - Security headers and CSP

Generation Task 6 - Create Testing Suite:
  DEVELOP comprehensive tests:
    - Unit tests for models and forms
    - Integration tests for views
    - HTMX interaction tests
    - Security tests
```

### Implementation Details

**Django Settings:**
```python
# Settings organization for development/production
# Security settings with proper defaults
# Static/media file configuration
# Database configuration
# Installed apps with HTMX/Alpine.js support
```

**HTMX Patterns:**
```html
<!-- HTMX form submission -->
<form hx-post="/submit" hx-target="#result">
  {% csrf_token %}
  {{ form }}
  <button type="submit">Submit</button>
</form>
<div id="result"></div>

<!-- HTMX partial update -->
<button hx-get="/items" hx-target="#items" hx-swap="innerHTML">
  Load Items
</button>
<div id="items"></div>
```

**Alpine.js Components:**
```html
<!-- Alpine.js component -->
<div x-data="{ count: 0 }">
  <button x-on:click="count++">Increment</button>
  <span x-text="count"></span>
</div>
```

### Integration Points

```yaml
DJANGO_FRAMEWORK:
  - models: Use Django models for data storage
  - views: Implement views that work with and without HTMX
  - templates: Leverage Django templates with HTMX/Alpine.js enhancements
  - forms: Use Django forms with proper validation

HTMX_INTEGRATION:
  - attributes: Use HTMX attributes in Django templates
  - headers: Handle HTMX-specific headers in Django views
  - responses: Return partial templates for HTMX requests
  - events: Use HTMX events for client-side interactions

ALPINE_JS_INTEGRATION:
  - components: Create Alpine.js components for complex interactions
  - initialization: Ensure components initialize properly with HTMX
  - data_binding: Use Alpine.js data binding for reactive UI
  - events: Handle events in Alpine.js components
```

## Validation Loop

### Level 1: Application Structure Validation

```bash
# CRITICAL: Verify complete Django project structure
find . -type f | grep -E "(models\.py|views\.py|urls\.py|forms\.py|tests\.py)" | head -10
ls -la templates/
ls -la static/vendor/

# Verify Django management commands work
python manage.py check
python manage.py makemigrations --dry-run

# Expected: All required files present, Django project functional
# If missing: Generate missing components following established patterns
```

### Level 2: Content Quality Validation

```bash
# Verify Django + HTMX + Alpine.js content accuracy
grep -r "hx-" templates/ | head -5
grep -r "x-data\|x-on\|x-show" templates/ | head -5
grep -r "csrf_token" templates/ | head -5

# Check for technology-specific patterns
grep -r "class.*View" apps/*/views.py | head -5
grep -r "ModelForm\|Form" apps/*/forms.py | head -5

# Expected: HTMX attributes, Alpine.js directives, Django patterns present
# If issues: Add proper technology-specific content
```

### Level 3: Functional Validation

```bash
# Test Django application functionality
python manage.py test

# Test HTMX interactions (manual testing or integration tests)
# Verify forms work with and without JavaScript
# Check that partial updates work correctly

# Expected: All tests pass, HTMX interactions work
# If failing: Debug implementation and fix issues
```

### Level 4: Security Testing

```bash
# Verify security implementation
python manage.py check --deploy

# Check for CSRF protection
grep -r "csrf_token" templates/

# Verify security headers (in production settings)
grep -r "SECURE_" {project_name}/settings/

# Expected: Security measures properly implemented
# If issues: Add missing security features
```

## Final Validation Checklist

### Django + HTMX + Alpine.js Application Completeness

- [ ] Complete Django project structure with apps, templates, static files
- [ ] HTMX-powered dynamic UI elements working correctly
- [ ] Alpine.js components for complex interactions
- [ ] Django models with proper relationships and validation
- [ ] Class-based views implementing CRUD operations
- [ ] Django forms with validation and error handling
- [ ] Security features properly implemented
- [ ] Testing suite covering all functionality
- [ ] Deployment-ready configuration

### Quality and Usability

- [ ] Progressive enhancement implemented (works with/without JavaScript)
- [ ] Responsive design working on all device sizes
- [ ] Accessibility considerations addressed
- [ ] Performance optimization techniques applied
- [ ] Clear documentation in README
- [ ] Example application demonstrating core concepts
- [ ] Proper error handling and user feedback

### Framework Integration

- [ ] Django best practices followed
- [ ] HTMX used appropriately for dynamic updates
- [ ] Alpine.js used for complex client-side interactions
- [ ] Technologies integrated smoothly
- [ ] Security best practices implemented
- [ ] Testing suite comprehensive and functional

---

## Anti-Patterns to Avoid

### Django Implementation

- ❌ Don't ignore Django's security features
- ❌ Don't write complex custom JavaScript when HTMX/Alpine.js can be used
- ❌ Don't break progressive enhancement - functionality should work without JavaScript
- ❌ Don't create overly complex Alpine.js components
- ❌ Don't forget to validate user input on the server

### HTMX Integration

- ❌ Don't forget CSRF tokens in HTMX forms
- ❌ Don't ignore HTMX's progressive enhancement philosophy
- ❌ Don't make every interaction an HTMX request
- ❌ Don't forget error handling for HTMX requests

### Alpine.js Integration

- ❌ Don't duplicate functionality between HTMX and Alpine.js
- ❌ Don't create overly complex Alpine.js components
- ❌ Don't forget to initialize Alpine.js on HTMX-swapped content
- ❌ Don't bind unsafe data without sanitization

### General Development

- ❌ Don't skip testing with JavaScript disabled
- ❌ Don't ignore accessibility considerations
- ❌ Don't forget performance optimization
- ❌ Don't create inconsistent UI/UX patterns