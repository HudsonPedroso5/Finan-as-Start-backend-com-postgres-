from app import app, db, Usuario

with app.app_context():
    # garante que tabelas existem
    db.create_all()
    client = app.test_client()
    resp = client.post('/cadastro', json={"nome":"Teste","email":"teste@example.com","senha":"senha123"})
    print('STATUS:', resp.status_code)
    print('BODY:', resp.get_data(as_text=True))
    user = Usuario.query.filter_by(email='teste@example.com').first()
    print('USER_IN_DB:', bool(user))
    if user:
        print('USER:', user.id, user.nome, user.email, user.senha_hash)
