
# ingest cisa kev datast
curl -X POST "http://localhost:8001/download" \
     -H "Content-Type: application/json" \
     -d '{"endpoint":"https://www.cisa.gov/sites/default/files/feeds/known_exploited_vulnerabilities.json", "source":"vulnerability_definition"}'


# map cisa kev dataset
curl -X POST "http://localhost:8002/map" \
     -H "Content-Type: application/json" \
     -d '{"meta_path":"./raw_data/vulnerability_definition/20251222035852.meta.json"}'


# transform cisa kev dataset
curl -X POST "http://localhost:8003/transform" \
     -H "Content-Type: application/json" \
     -d '{"raw_path":"/Users/rakeshkp/CascadeProjects/sm_data_agent/raw_data/vulnerability_definition/20251222035852.json",
          "mapping_path":"./mapping/vulnerability_definition.mapping.json",
          "entity":"vulnerability_definition"}'