import pytest
from blog.models import Post

@pytest.mark.django_db
def test_criar_post():
    post = Post.objects.create(
        title="Meu primeiro post",
        content="Conteúdo do post de teste"
    )
    assert post.title == "Meu primeiro post"
    assert post.content == "Conteúdo do post de teste"
    assert post.id is not None

@pytest.mark.django_db
def test_str_post():
    post = Post.objects.create(
        title="Título teste",
        content="Conteúdo"
    )
    assert str(post) == "Título teste"
    
@pytest.mark.django_db
def test_post_content():
    post = Post.objects.create(
        title="Post de teste",
        content="Testando o conteúdo do post"
    )
    assert len(post.content) > 0