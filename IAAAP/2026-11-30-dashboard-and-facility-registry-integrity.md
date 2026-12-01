# IAAAP — dashboard and facility registry integrity
30 November 2026. Public records analysis, not a safety advisory.

PROVEN: The official response dashboard's ArcGIS item metadata is readable through the public REST interface. It records creation on 24 November 2026 at 20:26:29 UTC and modification on 30 November at 22:26:28 UTC. Those are item metadata dates, not the dates of laboratory validation. A separately identified public web map configuration was retrieved directly from ArcGIS; it references two operational air-monitoring layers (Xact measurements and air sampling/monitoring locations). This is a partial configuration, not the complete current dashboard. Direct feature-layer metadata/count queries were unsuccessful; no observation rows retrieved. The map has a one-minute refresh setting, which is not proof of measurement or publication cadence. The configuration provides a route for future machine-readable reconciliation rather than reliance on the interactive viewer alone.

PROVEN: Iowa DNR facility records 311131534 and 311256983 both display a Middletown address, but their displayed coordinate pairs are approximately 464 km apart (great-circle calculation, Earth radius 6371.0088 km). The first describes its point as the facility center with 20 m accuracy; the second describes a storage tank with 25 m accuracy. The reference types differ, but the discrepancy warrants correction review. The first record shows the Army as owner; the second lists American Ordnance/IAAAP. These registry fields are not a determination of legal title or contractual liability. EPA's permit notice independently locates the facility in Middletown and names the Army as emergency permittee. Each state record also repeats one historical closed spill identifier four times: eight displayed rows, two distinct identifiers, not eight separate incidents. Federal registry cross-link returned 404; ECHO detail did not load.

SUSPECTED: geocoding or record-association error and display duplication. UNVERIFIED: correct coordinates, source-system cause, downstream propagation, current sample records, and any impact on actual emergency response. No evidence that this registry issue affected EPA sampling or caused harm. EPA's 30 November soil findings remain favorable for the reported cohort; further results pending. The eight-document response register is unchanged. The Army advisory, Illinois and Missouri updates, and November 23 appellate opinion were checked; no new signed procurement modification or settlement retrieved. A third-party preservation project, After the Plume, provided a pointer to the ArcGIS web map; its independent archive claims were not byte-verified. Original source download failed DNS; this publication is derived analysis, not original source archival bytes.

Unsent requests: Iowa DNR data steward — authoritative facility ID crosswalk, coordinate lineage, accuracy designation, duplicate display explanation, correction history and downstream synchronization. EPA Region 7 — dated anonymized exports, validation flags, reporting limits, schema and web map/version history, aggregate counts by medium, and separately preserved laboratory reports. Army contracting and payment offices — signed MuniRem modification and settlement/payment documentation. No request submitted. No residential identifiers or detailed site locations reproduced.

Sources:
- https://www.arcgis.com/sharing/rest/content/items/1ddcf8b9d8314971b00dac8893ae9cd6?f=pjson
- https://www.arcgis.com/sharing/rest/content/items/55521a18cb4849089d04c8575b5f8ccb/data?f=json
- https://facilityexplorer.iowadnr.gov/FacilityExplorer/SiteDetail.aspx?facID=311131534
- https://facilityexplorer.iowadnr.gov/FacilityExplorer/SiteDetail.aspx?facID=311256983
- https://www.epa.gov/ia/iowa-army-ammunition-plant-middletown-iowa-3
- https://www.epa.gov/newsreleases/new-lab-results-epa-provides-first-soil-update-latest-sample-results-received
- https://response.epa.gov/site/doc_list.aspx?site_id=17211
- https://aftertheplume.com/sources/
- https://ecf.ca8.uscourts.gov/opndir/26/11/263374P.pdf
