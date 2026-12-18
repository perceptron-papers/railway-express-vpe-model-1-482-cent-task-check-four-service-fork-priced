from railway_vpe_model import task_cost, vpe_cost
assert task_cost(20, 1.0, 0.30)["total_cents"] == 1.482
assert vpe_cost(20)["total_cents"] == 4.82
print("ok")
