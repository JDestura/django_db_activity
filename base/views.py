import xml.etree.ElementTree as ET
from django.http import HttpResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Message


def xml_response(xml, status=200):
    return HttpResponse(xml, content_type="application/xml", status=status)


@csrf_exempt
def create_message(request, message_id=None):

    # ---------------- CREATE (POST) ----------------
    if request.method == "POST":
        try:
            tree = ET.fromstring(request.body)

            message = Message.objects.create(
                name=tree.find("name").text,
                email=tree.find("email").text,
                content=tree.find("content").text
            )

            return xml_response(f"""
            <response>
                <status>success</status>
                <id>{message.id}</id>
                <message>Saved successfully</message>
            </response>
            """)
        except Exception:
            return xml_response(
                "<error>Invalid XML format</error>", status=400
            )

    # ---------------- READ (GET) ----------------
    if request.method == "GET":

        # Get single message
        if message_id:
            try:
                message = Message.objects.get(id=message_id)
                return xml_response(f"""
                <message>
                    <id>{message.id}</id>
                    <name>{message.name}</name>
                    <email>{message.email}</email>
                    <content>{message.content}</content>
                    <created_at>{message.created_at}</created_at>
                </message>
                """)
            except Message.DoesNotExist:
                return xml_response(
                    "<error>Message not found</error>", status=404
                )

        # Get all messages
        messages = Message.objects.all()
        xml = "<messages>"

        for m in messages:
            xml += f"""
            <message>
                <id>{m.id}</id>
                <name>{m.name}</name>
                <email>{m.email}</email>
                <content>{m.content}</content>
            </message>
            """

        xml += "</messages>"
        return xml_response(xml)

    # ---------------- UPDATE (PUT) ----------------
    if request.method == "PUT":
        if not message_id:
            return xml_response(
                "<error>Message ID required</error>", status=400
            )

        try:
            message = Message.objects.get(id=message_id)
            tree = ET.fromstring(request.body)

            message.name = tree.find("name").text
            message.email = tree.find("email").text
            message.content = tree.find("content").text
            message.save()

            return xml_response("<response>Updated successfully</response>")
        except Message.DoesNotExist:
            return xml_response(
                "<error>Message not found</error>", status=404
            )

    # ---------------- DELETE ----------------
    if request.method == "DELETE":
        if not message_id:
            return xml_response(
                "<error>Message ID required</error>", status=400
            )

        try:
            Message.objects.get(id=message_id).delete()
            return xml_response("<response>Deleted successfully</response>")
        except Message.DoesNotExist:
            return xml_response(
                "<error>Message not found</error>", status=404
            )

    return xml_response("<error>Invalid request</error>", status=400)