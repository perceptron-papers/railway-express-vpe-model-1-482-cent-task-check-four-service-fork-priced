"""Price Railway Express Virtual Production Environments from listed rates.

Launch: Dec 17, 2026, https://blog.railway.com/p/railway-express-release
Listed VM rates (railway.com/pricing, read Dec 18, 2026): memory
$0.000463 per GB-minute while awake ($20/GB-month), CPU $0.000926 per
vCPU-minute of active use ($40/vCPU-month). Tokens are billed separately at
provider rates and are not in any number here. No Railway account was used;
competitor numbers are listed, not measured.
"""
import json

MEM_GB_MIN = 0.000463   # listed, while awake, idle or not
CPU_VCPU_MIN = 0.000926  # listed, active use only


def task_cost(minutes, mem_gb, cpu_cores_avg):
    """One agent task: memory held the whole time, CPU at its average."""
    mem = minutes * mem_gb * MEM_GB_MIN
    cpu = minutes * cpu_cores_avg * CPU_VCPU_MIN
    return {"memory_usd": round(mem, 6), "cpu_usd": round(cpu, 6),
            "total_usd": round(mem + cpu, 6),
            "total_cents": round((mem + cpu) * 100, 3)}


def vpe_cost(minutes=20):
    """Defined four-service VPE, Railway's own example shape: web server,
    worker, Redis, Postgres. Memory held and average CPU per service are
    stated assumptions, not Railway figures."""
    services = {  # name: (GB held, avg cores)
        "web": (1.0, 0.30), "worker": (1.0, 0.30),
        "redis": (0.5, 0.05), "postgres": (1.0, 0.20),
    }
    per = {n: task_cost(minutes, gb, cores)["total_usd"]
           for n, (gb, cores) in services.items()}
    total = sum(per.values())
    return {"minutes": minutes, "per_service_usd": per,
            "total_usd": round(total, 4), "total_cents": round(total * 100, 2),
            "hundred_vpes_usd": round(total * 100, 2)}


def idle_awake(mem_gb=3.5, hours=24):
    """Memory bills while awake even at zero CPU. A VPE left up overnight."""
    return {"mem_gb": mem_gb, "hours": hours,
            "usd": round(mem_gb * hours * 60 * MEM_GB_MIN, 4)}


if __name__ == "__main__":
    print(json.dumps({
        "railway_claim_check_20min_1gb_0_3core": task_cost(20, 1.0, 0.30),
        "hundred_claim_tasks_usd": round(task_cost(20, 1.0, 0.30)["total_usd"] * 100, 2),
        "four_service_vpe_20min": vpe_cost(20),
        "four_service_vpe_60min": vpe_cost(60),
        "idle_awake_overnight_3_5gb_24h": idle_awake(),
        "memory_share_of_claim_task_pct": round(
            task_cost(20, 1.0, 0.30)["memory_usd"]
            / task_cost(20, 1.0, 0.30)["total_usd"] * 100, 1),
    }, indent=2))
