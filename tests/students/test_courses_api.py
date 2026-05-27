import pytest

from tests.conftest import course_factory


@pytest.mark.django_db
class TestCourseApi:
    def test_retrieve_courses(self, client, course_factory):
        course = course_factory(name='First Course')
        url = f'/api/v1/courses/{course.id}/'

        response = client.get(url)
        data = response.json()

        assert response.status_code == 200
        assert data['name'] == course.name


    def test_list_courses(self, client, course_factory):
        course_factory(name='Course 1')
        course_factory(name='Course 2')
        url = '/api/v1/courses/'

        response = client.get(url)
        data = response.json()

        assert response.status_code == 200
        assert len(data) == 2
        assert {item['name'] for item in data} == {'Course 1', 'Course 2'}


    def test_filter_courses_by_id(self, client, course_factory):
        course1 = course_factory(name='Course A')
        course_factory(name='Course B')
        url = f'/api/v1/courses/?id={course1.id}'

        response = client.get(url)
        data = response.json()

        assert response.status_code == 200
        assert data[0]['id'] == course1.id


    def test_filter_courses_by_name(self, client, course_factory):
        course_factory(name='Python Advanced')
        course_factory(name='Python Basic')
        url = '/api/v1/courses/?name=Python Basic'

        response = client.get(url)
        data = response.json()

        assert response.status_code == 200
        assert data[0]['name'] == 'Python Basic'


    def test_create_course(self, client):
        url = '/api/v1/courses/'
        payload = {'name': 'Test Course'}

        response = client.post(url, data=payload)
        data = response.json()

        assert response.status_code == 201
        assert data['name'] == payload['name']


    def test_update_course(self, client, course_factory):
        course = course_factory(name='Updated Course')
        url = f'/api/v1/courses/{course.id}/'
        payload = {'name': course.name}

        response = client.patch(url, data=payload)
        data = response.json()

        assert response.status_code == 200
        assert data['name'] == payload['name']


    def test_delete_course(self, client, course_factory):
        course = course_factory(name='Deleted Course')
        url = f'/api/v1/courses/{course.id}/'

        response = client.delete(url)

        assert response.status_code == 204

        response_get = client.get(url)
        assert response_get.status_code == 404