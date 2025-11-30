from rest_framework.decorators import api_view
from rest_framework.response import Response
from .serializers import TaskInputSerializer
from .scoring import compute_scores, CircularDependencyError
import json

@api_view(["POST"])
def analyze_tasks(request):
    tasks = request.data.get("tasks", [])
    strategy = request.data.get("strategy", "balance")

    serializer = TaskInputSerializer(data=tasks, many=True)
    serializer.is_valid(raise_exception=True)

    try:
        result = compute_scores(serializer.validated_data, strategy)
    except CircularDependencyError as e:
        return Response({"error": str(e)}, status=400)

    return Response(result)

@api_view(["POST"])
def suggest_tasks(request):
    tasks = request.data.get("tasks", [])
    strategy = request.data.get("strategy", "balance")

    serializer = TaskInputSerializer(data=tasks, many=True)
    serializer.is_valid(raise_exception=True)

    result = compute_scores(serializer.validated_data, strategy)
    return Response(result[:3])
