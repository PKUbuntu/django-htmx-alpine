---
name: "Task Manager PRP"
description: "PRP for a Django + HTMX + Alpine.js Task Manager Application"
---

# Task Manager Application PRP

## Purpose

Create a task management application using Django as the backend, HTMX for dynamic HTML updates, and Alpine.js for reactive components. This application will allow users to create, view, update, and delete tasks with a modern, responsive UI that provides seamless user experience without full page reloads.

## Core Principles

1. **Progressive Enhancement**: Core functionality works without JavaScript, enhanced with HTMX and Alpine.js
2. **Server-Side First**: Leverage Django's powerful backend capabilities as the primary approach
3. **Minimal JavaScript**: Use HTMX and Alpine.js only when needed, avoid custom JavaScript
4. **Security Focus**: Implement Django's security features rigorously
5. **Performance Optimization**: Optimize for fast loading and responsive interactions

## Goals

1. Create a Django application for task management
2. Implement HTMX for dynamic task operations (create, update, delete)
3. Use Alpine.js for client-side interactions (filtering, modals)
4. Ensure responsive design that works on all devices
5. Implement comprehensive security measures
6. Create a testing suite for all functionality
7. Provide deployment-ready configuration

## Technology Research

### Django Patterns
- Class-based views for CRUD operations
- Django forms for input validation
- Template inheritance for consistent layout
- Custom template tags for reusable components

### HTMX Integration
- hx-post for form submissions
- hx-get for data retrieval
- hx-delete for item removal
- hx-target and hx-swap for DOM updates
- hx-trigger for event handling

### Alpine.js Components
- x-data for reactive state management
- x-show for conditional rendering
- x-model for form binding
- x-on for event handling

## Implementation Plan

### 1. Project Setup
- Create Django project structure
- Configure settings for development and production
- Set up URL routing
- Create requirements.txt

### 2. Data Model Implementation
- Create Task model with fields:
  - title (CharField)
  - description (TextField)
  - completed (BooleanField)
  - created_at (DateTimeField)
  - updated_at (DateTimeField)
- Generate and apply migrations

### 3. View Implementation
- TaskListView: Display all tasks with filtering capabilities
- TaskCreateView: Handle task creation with HTMX form submission
- TaskUpdateView: Handle task status updates with HTMX
- TaskDeleteView: Handle task deletion with HTMX and Alpine.js confirmation
- TaskSearchView: Handle search functionality with debounced HTMX requests

### 4. Template Creation
- base.html: Main template with HTMX and Alpine.js libraries
- task_list.html: Task listing with filtering and search
- task_form.html: Form for creating new tasks
- task_item.html: Partial template for individual tasks
- components/confirm_modal.html: Alpine.js powered confirmation modal

### 5. HTMX Integration
- Implement hx-post for task creation form
- Implement hx-patch for task status updates
- Implement hx-delete for task removal
- Implement hx-get with debounce for search functionality
- Configure hx-target and hx-swap for DOM updates

### 6. Alpine.js Components
- Task filtering component (all, active, completed)
- Confirmation modal for task deletion
- Search input with debouncing

### 7. Security Implementation
- CSRF protection for all forms
- XSS prevention through Django's auto-escaping
- SQL injection protection through Django's ORM

### 8. Testing
- Unit tests for models
- Integration tests for views
- HTMX functionality tests
- Alpine.js component tests

### 9. Documentation
- Update README with setup and usage instructions
- Document HTMX and Alpine.js integration patterns
- Provide examples of usage

## Validation Steps

1. Verify all CRUD operations work correctly
2. Test HTMX functionality without JavaScript (should degrade gracefully)
3. Confirm Alpine.js components work as expected
4. Validate security measures are in place
5. Run test suite and ensure all tests pass
6. Check responsive design on different device sizes
7. Verify performance optimization techniques

## Success Criteria

- [ ] Django project with task management functionality
- [ ] HTMX-powered dynamic UI elements working
- [ ] Alpine.js components for filtering and modals
- [ ] Responsive design working on all device sizes
- [ ] Security best practices implemented
- [ ] Testing suite covering all functionality
- [ ] Deployment-ready configuration
- [ ] Comprehensive documentation in README