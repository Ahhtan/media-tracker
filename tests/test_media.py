def _create_item(client, auth_headers, **overrides):
    payload = {
        "title": "Attack on Titan",
        "media_type": "manga",
        "status": "reading",
    }
    payload.update(overrides)
    return client.post("/media/", json=payload, headers=auth_headers)
 
 
def test_create_media_item_requires_auth(client):
    resp = client.post(
        "/media/",
        json={"title": "No Auth", "media_type": "book", "status": "planned"},
    )
    assert resp.status_code == 401
 
 
def test_create_and_get_media_item(client, auth_headers):
    create_resp = _create_item(client, auth_headers)
    assert create_resp.status_code == 201
    item_id = create_resp.json()["id"]
 
    get_resp = client.get(f"/media/{item_id}", headers=auth_headers)
    assert get_resp.status_code == 200
    assert get_resp.json()["title"] == "Attack on Titan"
 
 
def test_list_media_items_filters_by_status(client, auth_headers):
    _create_item(client, auth_headers, title="Reading One", status="reading")
    _create_item(client, auth_headers, title="Completed One", status="completed")
 
    resp = client.get("/media/?status=completed", headers=auth_headers)
    assert resp.status_code == 200
    titles = [item["title"] for item in resp.json()]
    assert titles == ["Completed One"]
 
 
def test_update_media_item(client, auth_headers):
    item_id = _create_item(client, auth_headers).json()["id"]
    resp = client.patch(
        f"/media/{item_id}", json={"status": "completed"}, headers=auth_headers
    )
    assert resp.status_code == 200
    assert resp.json()["status"] == "completed"
 
 
def test_delete_media_item(client, auth_headers):
    item_id = _create_item(client, auth_headers).json()["id"]
    delete_resp = client.delete(f"/media/{item_id}", headers=auth_headers)
    assert delete_resp.status_code == 204
 
    get_resp = client.get(f"/media/{item_id}", headers=auth_headers)
    assert get_resp.status_code == 404
 
 
def test_get_nonexistent_item_returns_404(client, auth_headers):
    resp = client.get("/media/99999", headers=auth_headers)
    assert resp.status_code == 404
 
 
def test_user_cannot_access_another_users_item(client):
    # user A creates an item
    client.post(
        "/auth/register", json={"email": "userA@example.com", "password": "pass123"}
    )
    login_a = client.post(
        "/auth/login", data={"username": "userA@example.com", "password": "pass123"}
    )
    headers_a = {"Authorization": f"Bearer {login_a.json()['access_token']}"}
    item_id = _create_item(client, headers_a).json()["id"]
 
    # user B tries to access it
    client.post(
        "/auth/register", json={"email": "userB@example.com", "password": "pass123"}
    )
    login_b = client.post(
        "/auth/login", data={"username": "userB@example.com", "password": "pass123"}
    )
    headers_b = {"Authorization": f"Bearer {login_b.json()['access_token']}"}
 
    resp = client.get(f"/media/{item_id}", headers=headers_b)
    assert resp.status_code == 403
