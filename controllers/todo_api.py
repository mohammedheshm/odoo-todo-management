import math

from odoo import http
from odoo.http import request, route
import json
from urllib.parse import parse_qs


class TodoApi(http.Controller):

    @http.route("/api/test", methods=["GET"], type="http", auth="none", csrf=False)
    def test_endpoint(self):
        print("inside test_endpoint method")
        return "Hello from API"

    @http.route("/api/tasks/<int:task_id>", methods=['GET'], type="http", auth="none", csrf=False)
    def get_task(self, task_id):
        try:
            task_id = request.env['todo'].sudo().search([('id', '=', task_id)])
            if not task_id:
                return request.make_json_response({
                    "error": "Task not found"
                }, status=404)
            return request.make_json_response({
                "id": task_id.id,
                "task_name": task_id.task_name,
                "description": task_id.description,
                "estimated_time": task_id.estimated_time,
                "is_late": task_id.is_late,
                "total_time": task_id.total_time,
                "due_date": str(task_id.due_date) if task_id.due_date else None,
                "state": task_id.state,
                "assign_to": {
                    "id": task_id.assign_to.id,
                    "name": task_id.assign_to.name,
                } if task_id.assign_to else None
            }, status=200)

        except Exception as error:
            return request.make_json_response(
                {"message": str(error)},
                status=500
            )

    @route("/api/tasks/", methods=['POST'], type="http", auth="none", csrf=False)
    def create_task(self):
        args = request.httprequest.data.decode()
        vals = json.loads(args)
        if not vals.get('task_name'):
            return request.make_json_response({
                "error": "Task name is required"
            }, status=400)
        res = request.env['todo'].sudo().create(vals)
        try:
            if res:
                return request.make_json_response({
                    "message": "Task created successfully",
                    "id": res.id,
                    "task_name": res.task_name,
                }, status=201)
        except Exception as error:
            return request.make_json_response({
                "message": str(error)
            }, status=400)

    @route("/api/tasks/<int:task_id>", methods=["PUT"], type="http", auth="none", csrf=False)
    def update_task(self, task_id):
        try:
            task_id = request.env['todo'].sudo().search([('id', '=', task_id)])
            if not task_id:
                return request.make_json_response({
                    "error": "Task ID doesn't exist!"
                }, status=404)
            args = request.httprequest.data.decode()
            vals = json.loads(args)
            task_id.write(vals)
            return request.make_json_response({
                "message": "Property has been updated successfully",
                "id": task_id.id,
                "task_name": task_id.task_name,
            }, status=200)
        except Exception as error:
            return request.make_json_response({
                "message": str(error)
            }, status=400)

    @route("/api/tasks/<int:task_id>", methods=["DELETE"], type="http", auth="none", csrf=False)
    def delete_task(self, task_id):
        try:
            task_id = request.env['todo'].sudo().search([('id', '=', task_id)])
            if not task_id:
                return request.make_json_response({
                    "error": "Task ID doesn't exist!"
                }, status=400)
            task_id.unlink()
            return request.make_json_response({
                "message": "Property has been deleted successfully",
            }, status=200)
        except Exception as error:
            return request.make_json_response({
                "message": str(error)
            }, status=400)

    @route("/api/all_tasks/", methods=["GET"], type="http", auth="none", csrf=False)
    def get_all_tasks(self):
        try:
            params = parse_qs(request.httprequest.query_string.decode('utf-8'))

            page = int(params.get('page', [1])[0])
            limit = int(params.get('limit', [5])[0])
            offset = (page - 1) * limit
            total_tasks = request.env['todo'].sudo().search_count([])
            tasks = request.env['todo'].sudo().search([], order='id desc', limit=limit, offset=offset)

            result = []
            for task in tasks:
                result.append({
                    "id": task.id,
                    "task_name": task.task_name,
                    "description": task.description,
                    "estimated_time": task.estimated_time,
                    "total_time": task.total_time,
                    "is_late": task.is_late,
                    "due_date": str(task.due_date) if task.due_date else None,
                    "state": task.state,
                    "assign_to": {
                        "id": task.assign_to.id,
                        "name": task.assign_to.name,
                    } if task.assign_to else None
                })

            total_pages = math.ceil(total_tasks / limit) if limit else 1

            return request.make_json_response({
                "page": page,
                "limit": limit,
                "total": total_tasks,
                "total_pages": total_pages,
                "tasks": result
            }, status=200)

        except Exception as error:
            return request.make_json_response(
                {"message": str(error)},
                status=500
            )
