
from unittest.mock import MagicMock, patch

import app as flask_app


@patch("app.get_db_connection")
def test_home_page(mock_get_db):
    mock_db = MagicMock()
    mock_cursor = MagicMock()

    mock_get_db.return_value = mock_db
    mock_db.cursor.return_value = mock_cursor

    mock_cursor.fetchall.return_value = [
        {"id": 1, "name": "Learn Docker", "completed": False},
        {"id": 2, "name": "Learn Jenkins", "completed": True}
    ]

    client = flask_app.app.test_client()

    response = client.get("/")

    assert response.status_code == 200
    assert b"Learn Docker" in response.data
    assert b"Learn Jenkins" in response.data

    mock_cursor.execute.assert_called_once_with("SELECT * FROM task")
    mock_cursor.close.assert_called_once()
    mock_db.close.assert_called_once()



@patch("app.get_db_connection")
def test_add_task(mock_get_db):
    mock_db = MagicMock()
    mock_cursor = MagicMock()

    mock_get_db.return_value = mock_db
    mock_db.cursor.return_value = mock_cursor

    client = flask_app.app.test_client()

    response = client.post(
        "/add-task",
        data={"task": "Learn Jenkins"}
    )

    assert response.status_code == 302

    mock_cursor.execute.assert_called_once_with(
        "INSERT INTO task (name, completed) VALUES (%s, %s)",
        ("Learn Jenkins", False)
    )

    mock_db.commit.assert_called_once()
    mock_cursor.close.assert_called_once()
    mock_db.close.assert_called_once()



@patch("app.get_db_connection")
def test_complete_task(mock_get_db):
    mock_db = MagicMock()
    mock_cursor = MagicMock()

    mock_get_db.return_value = mock_db
    mock_db.cursor.return_value = mock_cursor

    client = flask_app.app.test_client()

    response = client.get("/complete-task/1")

    assert response.status_code == 302

    mock_cursor.execute.assert_called_once_with(
        "UPDATE task SET completed=%s WHERE id=%s",
        (True, 1)
    )

    mock_db.commit.assert_called_once()
    mock_cursor.close.assert_called_once()
    mock_db.close.assert_called_once()



@patch("app.get_db_connection")
def test_delete_task(mock_get_db):
    mock_db = MagicMock()
    mock_cursor = MagicMock()

    mock_get_db.return_value = mock_db
    mock_db.cursor.return_value = mock_cursor

    client = flask_app.app.test_client()

    response = client.get("/delete-task/1")

    assert response.status_code == 302

    mock_cursor.execute.assert_called_once_with(
        "DELETE FROM task WHERE id=%s",
        (1,)
    )

    mock_db.commit.assert_called_once()
    mock_cursor.close.assert_called_once()
    mock_db.close.assert_called_once()
