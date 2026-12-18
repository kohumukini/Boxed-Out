# Requirements: Truck GeoMapper

## 1. Vision

- **User:** a single independent commercial truck driver.
- **Delivery:** developed locally first, deployed afterwards.

## 2. Data Coverage, Not Legal Compliance

Public data updates too slowly to prove a route is legal (bridge inspections are on a 24-month cycle, and law changes cannot be tracked). Therefore:

- The system never claims a route is legal or compliant.
- Results state that they are based on retrieved data, with its source and retrieval date.
- "No restrictions found" means none in the retrieved data. Verification stays with the driver.
<!-- Deferred (see DEFER.md): regulation text storage
- **Open:** whether to store the regulation texts themselves, so a result can point to the exact text used.
-->

## 3. MVP Requirements

1. **Truck specifications:** enter and save height, weight, length, width and hazmat status.
<!-- Deferred (see DEFER.md): natural language input
2. **Haul description:** plain English, e.g. "Hauling a 14ft tall trailer with propane from Seattle to Portland".
-->
3. **Routing:** calculate a route with an external service and check it against the truck's limits<!-- Deferred (see DEFER.md): and retrieved state DOT regulations -->.
4. **Alerts:** highlight reported restrictions along the route (low clearances, weight limits, hazmat bans).
5. **Map:** show the route on an interactive map with the alerts<!-- Deferred (see DEFER.md): and the retrieved regulation text -->.

## 4. Constraints

<!-- Deferred (see DEFER.md): AI cost constraint
- **Cost:** keep LLM and embedding usage within free or low-cost tiers.
-->
- **Scope:** build only what the current step needs (YAGNI).
