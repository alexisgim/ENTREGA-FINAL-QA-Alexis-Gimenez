from pages.post_apy_page import PostsApi
from utils.logger import logger
import pytest_check as check

api = PostsApi()

def test_get_one_posts():
    logger.info("Obteniendo un posts")

    response = api.get_one_post(1)

    check.equal(
        response.status_code,
        200,
        "STATUS INCORRECTO"
    )

    body = response.json()
    check.equal(
        body["id"],
        1,
        "EL ID NO COINCIDE"    
    )

def test_posts():
    logger.info("Obteniendo TODOS posts")
    response = api.get_posts()
    
    check.equal(
        response.status_code,
        200,
        "STATUS INCORRECTO"
    )

    posts = response.json()

    check.is_true(
        isinstance(posts,list),
        "LA RESPUESTA NO ES UNA LISTA"
    )
    
    check.is_true(
        len(posts) >0,
        "No se obtuvieron posts"
    )

    

def test_create_post(post_data):
    
    logger.info("CREANDO UN POSTS")

    response = api.create_posts(
        post_data["title"],
        post_data["body"],
        post_data["userId"]
    )

    check.equal(
        response.status_code,
        201,
        "NO SE CREO EL POST"
    )
