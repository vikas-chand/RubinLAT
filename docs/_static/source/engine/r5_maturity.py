"""Protected R5 maturity gate; availability and acquisition receipts are distinct."""
def maturity(evidence, stop):
    if min(evidence.get('ft1_horizon',-1),evidence.get('ft2_horizon',-1)) < stop: return 'WAITING_DATA'
    required = stop+72*3600
    query = evidence.get('query',{})
    if (min(evidence['ft1_horizon'],evidence['ft2_horizon']) >= required
        and evidence.get('ft2_refetched_met',-1) >= required
        and evidence.get('snapshot_met',-1) > required
        and evidence.get('full_window_refetch')
        and query.get('met_start',float('inf')) <= evidence.get('anchor_t0',-float('inf'))
        and query.get('met_stop',-1) >= stop
        and evidence.get('query_url') and evidence.get('provisional_query_url')
        and evidence['query_url'] != evidence['provisional_query_url']): return 'FINAL'
    return 'PROVISIONAL'
