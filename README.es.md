# Playbook de Gobernanza de IA

Plantillas listas para usar y una pequeña herramienta CLI para llevar un caso de uso de IA generativa desde la idea hasta producción **de forma segura**, considerando la **Ley 21.719** (Chile), NIST AI RMF, ISO/IEC 42001 y el EU AI Act.

## Para quién es

Pymes y empresas medianas de Latinoamérica que quieren usar IA pero no tienen material práctico de gobernanza: checklist previo a producción, evaluación de impacto en datos personales, comparación de proveedores y política de uso para empleados.

Cada requisito legal o de riesgo se traduce a un **control técnico concreto**.

## Contenido

1. [Checklist de puesta en producción](docs/01-production-readiness-checklist.md)
2. [Evaluación de impacto en protección de datos (EIPD) — Ley 21.719](docs/02-dpia-template-ley-21719.md)
3. [Matriz de comparación de proveedores de IA](docs/03-vendor-comparison-matrix.md)
4. [Política de uso aceptable de IA generativa](docs/04-acceptable-use-policy.md)
5. [Guía de clasificación de riesgo](docs/05-risk-classification-guide.md)
6. [Mapa de equivalencias entre marcos (crosswalk)](docs/06-frameworks-crosswalk.md)
7. [CLI `risk-triage`](tools/risk_triage/): entrega un nivel de riesgo y los controles requeridos a partir de un JSON de entrada.

Requiere Python 3.10 o superior, sin dependencias:

```bash
git clone https://github.com/crisvd/ai-governance-playbook && cd ai-governance-playbook
python -m tools.risk_triage examples/cv-screening.json
```

## Aviso

Material educativo y operativo, **no constituye asesoría legal**. La Ley 21.719 debía entrar en vigencia el 1 de diciembre de 2026; la **Ley 21.855 (publicada el 23 de noviembre de 2026) la postergó al 15 de octubre de 2027**, según fuentes secundarias revisadas el 25 de diciembre de 2026. **Confírmalo en el texto oficial** en [LeyChile](https://www.bcn.cl/leychile/navegar?idNorma=1209272). Los datos de proveedores cambian: completa la matriz con el contrato/DPA vigente y fecha cada dato.

Licencia MIT. Cómo se usó IA: [AI-USAGE.md](AI-USAGE.md).
