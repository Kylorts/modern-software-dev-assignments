def test_delete_note(client):
    response = client.post("/notes/", json={"title": "ToDelete", "content": "Some content here"})
    assert response.status_code == 201
    note_id = response.json()["id"]

    response = client.delete(f"/notes/{note_id}")
    assert response.status_code == 204

    response = client.get(f"/notes/{note_id}")
    assert response.status_code == 404


def test_delete_note_not_found(client):
    response = client.delete("/notes/999999")
    assert response.status_code == 404


def test_create_note_title_too_short(client):
    response = client.post("/notes/", json={"title": "Hi", "content": "Some valid content"})
    assert response.status_code == 422


def test_create_note_content_too_short(client):
    response = client.post("/notes/", json={"title": "Valid Title", "content": "Short"})
    assert response.status_code == 422


def test_create_list_and_patch_notes(client):
    payload = {"title": "Test", "content": "Hello world"}
    response = client.post("/notes/", json=payload)
    assert response.status_code == 201, response.text
    data = response.json()
    assert data["title"] == "Test"
    assert "created_at" in data and "updated_at" in data

    response = client.get("/notes/")
    assert response.status_code == 200
    items = response.json()
    assert len(items) >= 1

    response = client.get("/notes/", params={"q": "Hello", "limit": 10, "sort": "-created_at"})
    assert response.status_code == 200
    items = response.json()
    assert len(items) >= 1

    note_id = data["id"]
    response = client.patch(f"/notes/{note_id}", json={"title": "Updated"})
    assert response.status_code == 200
    patched = response.json()
    assert patched["title"] == "Updated"


