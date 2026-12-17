from flask import Blueprint, jsonify, request
from ..models.masaje import Masaje
from ..database import db
from ..schemas import MasajeDTO, MasajeCreateDTO
from pydantic import ValidationError
import asyncio
import httpx
from aiocache import cached, SimpleMemoryCache
import logging

logger = logging.getLogger(__name__)

api_v1 = Blueprint('api_v1', __name__, url_prefix='/api/v1')

# 10-minute cache
@cached(ttl=600, cache=SimpleMemoryCache)
async def get_external_info(masaje_id: int):
    logger.info(f"Calling external API for massage {masaje_id}")
    url = f"https://dummyjson.com/products/{masaje_id}"

    async with httpx.AsyncClient() as client:
        resp = await client.get(url)
        if resp.status_code == 200:
            data = resp.json()
            return {
                "external_name": data.get("title"),
                "external_price": data.get("price")
            }

    logger.warning(f"Could not get external info for {masaje_id}")
    return {}

# GET all
@api_v1.route('/masajes', methods=['GET'])
def get_masajes():
    logger.info("GET /masajes")

    try:
        masajes = Masaje.query.all()
        logger.info(f"Fetched {len(masajes)} massages")

        return jsonify([MasajeDTO.from_orm(m).dict() for m in masajes])

    except Exception as e:
        logger.error(f"Error en GET /masajes: {str(e)}")
        return jsonify({"error": str(e)}), 500

# GET by ID
@api_v1.route('/masajes/<int:id>', methods=['GET'])
def get_masaje(id):
    logger.info(f"GET /masajes/{id}")

    try:
        masaje = db.session.get(Masaje, id)
        if not masaje:
            return jsonify({"error": "Massage not found"}), 404

        external_data = asyncio.run(get_external_info(id))

        result = MasajeDTO.from_orm(masaje).dict()
        result.update(external_data)

        logger.info(f"Massage {id} fetched successfully")

        return jsonify(result)

    except Exception as e:
        logger.error(f"Error en GET /masajes/{id}: {str(e)}")
        return jsonify({"error": str(e)}), 500

# POST
@api_v1.route('/masajes', methods=['POST'])
def create_masaje():
    logger.info("POST /masajes")

    try:
        data = MasajeCreateDTO(**request.json)
    except ValidationError as e:
        logger.warning(f"Validation error: {e.errors()}")
        return jsonify({"errors": e.errors()}), 400

    user_id = data.user_id

    usuario = db.session.execute(
        db.text("SELECT id FROM users WHERE id = :id"),
        {"id": user_id}
    ).fetchone()

    if not usuario:
        logger.warning("User does not exist, using a default one")

        usuario = db.session.execute(
            db.text("SELECT id FROM users LIMIT 1")
        ).fetchone()

        if not usuario:
            logger.error("There are no users in the database")
            return jsonify({"error": "There are no users in the database"}), 400

        user_id = usuario[0]

    masaje = Masaje(
        nombre=data.nombre,
        duracion=data.duracion,
        precio=data.precio,
        individual=data.individual,
        user_id=user_id,
        filename=data.filename
    )

    db.session.add(masaje)
    db.session.commit()

    logger.info(f"Massage created with ID {masaje.id}")

    return jsonify(MasajeDTO.from_orm(masaje).dict()), 201

# PUT
@api_v1.route('/masajes/<int:id>', methods=['PUT'])
def update_masaje(id):
    logger.info(f"PUT /masajes/{id}")

    masaje = db.session.get(Masaje, id)
    if not masaje:
        return jsonify({"error": "Massage not found"}), 404

    try:
        data = MasajeCreateDTO(**request.json)
    except ValidationError as e:
        logger.warning(f"Validation error: {e.errors()}")
        return jsonify({"errors": e.errors()}), 400

    user_id = data.user_id

    usuario = db.session.execute(
        db.text("SELECT id FROM users WHERE id = :id"),
        {"id": user_id}
    ).fetchone()

    if not usuario:
        logger.warning("User does not exist on update, using a default one")

        usuario = db.session.execute(
            db.text("SELECT id FROM users LIMIT 1")
        ).fetchone()

        if not usuario:
            logger.error("There are no users in the database")
            return jsonify({"error": "There are no users in the database"}), 400

        user_id = usuario[0]

    masaje.nombre = data.nombre
    masaje.duracion = data.duracion
    masaje.precio = data.precio
    masaje.individual = data.individual
    masaje.user_id = user_id
    masaje.filename = data.filename

    db.session.commit()

    logger.info(f"Massage {id} updated")

    return jsonify(MasajeDTO.from_orm(masaje).dict())

# DELETE
@api_v1.route('/masajes/<int:id>', methods=['DELETE'])
def delete_masaje(id):
    logger.info(f"DELETE /masajes/{id}")

    try:
        masaje = db.session.get(Masaje, id)
        if not masaje:
            return jsonify({"error": "Massage not found"}), 404

        db.session.delete(masaje)
        db.session.commit()

        logger.info(f"Massage {id} deleted")

        return jsonify({"message": "Deleted"})

    except Exception as e:
        logger.error(f"Error en DELETE /masajes/{id}: {str(e)}")
        return jsonify({"error": str(e)}), 500