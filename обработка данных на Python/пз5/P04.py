import requests


def mark_checked(base: str, ref: int, mark: str) -> bool:
    r = requests.post(
        f"{base.rstrip('/')}/marks",
        json={"ref": ref, "mark": mark},
        timeout=5,
    )
    if r.status_code == 204:
        return True
    if r.status_code == 404:
        return False
    r.raise_for_status()
    return False


if __name__ == "__main__":
    from unittest.mock import Mock, patch

    resp_204 = Mock()
    resp_204.status_code = 204
    resp_204.json.side_effect = AssertionError("r.json() should not be called")

    with patch(f"{__name__}.requests.post", return_value=resp_204) as mock_post:
        assert mark_checked("http://localhost:8000", 408, "осмотрено") is True
        assert mock_post.call_count == 1
        assert mock_post.call_args.kwargs["json"] == {"ref": 408, "mark": "осмотрено"}

    resp_404 = Mock()
    resp_404.status_code = 404

    with patch(f"{__name__}.requests.post", return_value=resp_404):
        assert mark_checked("http://localhost:8000", 999, "осмотрено") is False

    print("Задача 4: ОК")