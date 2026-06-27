import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
from .models import GameSession

@csrf_exempt
@require_http_methods(["POST"])
def save_replay(request):
    try:
        data = json.loads(request.body)
        session = GameSession.objects.create(
            player_name=data.get('player_name', 'Guest'),
            score=int(data['score']),
            duration=float(data['duration']),
            health=int(data['health']),
            ai_used=bool(data.get('ai_used', False)),
            telemetry=json.dumps(data['telemetry'])
        )
        return JsonResponse({
            "status": "success",
            "message": "Replay saved successfully",
            "id": session.id
        }, status=201)
    except (KeyError, ValueError, json.JSONDecodeError) as e:
        return JsonResponse({
            "status": "error",
            "message": f"Invalid data payload: {str(e)}"
        }, status=400)

@require_http_methods(["GET"])
def get_leaderboard(request):
    sessions = GameSession.objects.order_by('-score')[:10]
    leaderboard = []
    for s in sessions:
        leaderboard.append({
            "id": s.id,
            "player_name": s.player_name,
            "score": s.score,
            "duration": round(s.duration, 1),
            "health": s.health,
            "ai_used": s.ai_used,
            "date": s.created_at.strftime("%Y-%m-%d %H:%M")
        })
    return JsonResponse({"leaderboard": leaderboard})

@require_http_methods(["GET"])
def get_replay(request, pk):
    try:
        session = GameSession.objects.get(pk=pk)
        return JsonResponse({
            "id": session.id,
            "player_name": session.player_name,
            "score": session.score,
            "duration": session.duration,
            "health": session.health,
            "ai_used": session.ai_used,
            "telemetry": json.loads(session.telemetry),
            "date": session.created_at.strftime("%Y-%m-%d %H:%M")
        })
    except GameSession.DoesNotExist:
        return JsonResponse({
            "status": "error",
            "message": "Game session not found"
        }, status=404)
