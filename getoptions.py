from docling.datamodel.vlm_engine_options import ApiVlmEngineOptions, VlmEngineType
from docling.datamodel.pipeline_options import VlmConvertOptions, VlmPipelineOptions
from rich import print as rprint

# Haal alle beschikbare velden en hun beschrijvingen op
schema = ApiVlmEngineOptions.model_json_schema()
schema2 = VlmPipelineOptions.model_json_schema()
schema3 = VlmConvertOptions.model_json_schema()

# rprint(VlmConvertOptions.list_presets())
f = VlmConvertOptions.from_preset("granite_docling")
# f.model_spec.repo_id = "bla/granite-docling-258m-mlx"
rprint(f)
f.model_spec.engine_overrides[VlmEngineType.MLX].repo_id = "granite-docling-258m-mlx"
rprint(f.model_spec.engine_overrides[VlmEngineType.MLX].repo_id)

# Dit print de exacte namen van de variabelen die de klasse accepteert
# rprint(ApiVlmEngineOptions.model_fields)
# print(f"Beschikbare opties voor {schema['title']}:")
# for field_name, details in schema['properties'].items():
#     print(f"- {field_name}: {details.get('type')} (Default: {details.get('default')})")

# print(f"\nBeschikbare opties voor {schema2['title']}:")
# for field_name, details in schema2['properties'].items():
#     print(f"- {field_name}: {details.get('type')} (Default: {details.get('default')})")

# print(f"\nBeschikbare opties voor {schema3['title']}:")
# for field_name, details in schema3['properties'].items():
#     print(f"- {field_name}: {details.get('type')} (Default: {details.get('default')})")