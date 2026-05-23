"""
Unit Tests for Flask Task Manager App
These tests will be run automatically by Jenkins
"""

import pytest
import json
from app import app, tasks


@pytest.fixture
def client():
    """Create a test client for the Flask app"""
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client


@pytest.fixture(autouse=True)
def reset_tasks():
    """Reset tasks before each test"""
    global tasks
    tasks.clear()
    tasks.extend([
        {"id": 1, "title": "Test Task 1", "status": "pending", "created_at": "2026-05-20"},
        {"id": 2, "title": "Test Task 2", "status": "completed", "created_at": "2026-05-21"}
    ])


class TestHealthEndpoint:
    """Tests for the health check endpoint"""

    def test_health_endpoint_returns_200(self, client):
        """Test that health endpoint returns 200 status"""
        response = client.get('/health')
        assert response.status_code == 200

    def test_health_endpoint_returns_json(self, client):
        """Test that health endpoint returns JSON"""
        response = client.get('/health')
        data = json.loads(response.data)
        assert 'status' in data
        assert data['status'] == 'healthy'

    def test_health_endpoint_has_timestamp(self, client):
        """Test that health endpoint includes timestamp"""
        response = client.get('/health')
        data = json.loads(response.data)
        assert 'timestamp' in data


class TestHomeEndpoint:
    """Tests for the home page"""

    def test_home_page_loads(self, client):
        """Test that home page returns 200"""
        response = client.get('/')
        assert response.status_code == 200

    def test_home_page_has_content(self, client):
        """Test that home page contains expected content"""
        response = client.get('/')
        assert b'Task Manager' in response.data


class TestTaskAPI:
    """Tests for task API endpoints"""

    def test_get_all_tasks(self, client):
        """Test getting all tasks"""
        response = client.get('/api/tasks')
        assert response.status_code == 200

        data = json.loads(response.data)
        assert 'tasks' in data
        assert len(data['tasks']) == 2

    def test_get_single_task(self, client):
        """Test getting a single task by ID"""
        response = client.get('/api/tasks/1')
        assert response.status_code == 200

        data = json.loads(response.data)
        assert 'task' in data
        assert data['task']['id'] == 1
        assert data['task']['title'] == 'Test Task 1'

    def test_get_nonexistent_task(self, client):
        """Test getting a task that doesn't exist"""
        response = client.get('/api/tasks/999')
        assert response.status_code == 404

        data = json.loads(response.data)
        assert 'error' in data

    def test_create_task(self, client):
        """Test creating a new task"""
        new_task = {
            "title": "New Test Task",
            "status": "pending"
        }

        response = client.post(
            '/api/tasks',
            data=json.dumps(new_task),
            content_type='application/json'
        )

        assert response.status_code == 201

        data = json.loads(response.data)
        assert 'task' in data
        assert data['task']['title'] == 'New Test Task'
        assert data['task']['status'] == 'pending'

    def test_create_task_without_title(self, client):
        """Test creating a task without title (should fail)"""
        new_task = {"status": "pending"}

        response = client.post(
            '/api/tasks',
            data=json.dumps(new_task),
            content_type='application/json'
        )

        assert response.status_code == 400

        data = json.loads(response.data)
        assert 'error' in data

    def test_update_task(self, client):
        """Test updating an existing task"""
        update_data = {
            "title": "Updated Task",
            "status": "completed"
        }

        response = client.put(
            '/api/tasks/1',
            data=json.dumps(update_data),
            content_type='application/json'
        )

        assert response.status_code == 200

        data = json.loads(response.data)
        assert data['task']['title'] == 'Updated Task'
        assert data['task']['status'] == 'completed'

    def test_update_nonexistent_task(self, client):
        """Test updating a task that doesn't exist"""
        update_data = {"title": "Updated"}

        response = client.put(
            '/api/tasks/999',
            data=json.dumps(update_data),
            content_type='application/json'
        )

        assert response.status_code == 404

    def test_delete_task(self, client):
        """Test deleting a task"""
        response = client.delete('/api/tasks/1')
        assert response.status_code == 200

        # Verify task is deleted
        response = client.get('/api/tasks/1')
        assert response.status_code == 404

    def test_delete_nonexistent_task(self, client):
        """Test deleting a task that doesn't exist"""
        response = client.delete('/api/tasks/999')
        assert response.status_code == 404


class TestAboutPage:
    """Tests for the about page"""

    def test_about_page_loads(self, client):
        """Test that about page returns 200"""
        response = client.get('/about')
        assert response.status_code == 200

    def test_about_page_has_content(self, client):
        """Test that about page contains expected content"""
        response = client.get('/about')
        assert b'About' in response.data


class TestErrorHandlers:
    """Tests for error handlers"""

    def test_404_error(self, client):
        """Test 404 error handler"""
        response = client.get('/nonexistent-page')
        assert response.status_code == 404

        data = json.loads(response.data)
        assert 'error' in data


# Test summary
def test_summary():
    """This function documents what we're testing"""
    test_coverage = {
        "endpoints_tested": [
            "/health",
            "/",
            "/about",
            "/api/tasks",
            "/api/tasks/<id>"
        ],
        "http_methods_tested": ["GET", "POST", "PUT", "DELETE"],
        "test_count": 20,
        "coverage": "All major endpoints and error cases"
    }
    assert len(test_coverage["endpoints_tested"]) > 0
