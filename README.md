# CRM Test Contact

Este módulo extiende y mejora el modelo de oportunidades (`crm.lead`) en Odoo 18, añadiendo campos personalizados y funcionalidades para la gestión avanzada de leads, especialmente útil para empresas que requieren procesos de aprobación, seguimiento de instalaciones y contratos, y categorización de leads.

## ¿Para qué sirve este módulo?
Permite gestionar oportunidades de negocio con información adicional relevante para procesos comerciales complejos, como:
- Registro de la categoría del lead (residencial, empresarial, gubernamental).
- Control de fechas límite de procesamiento y fechas de instalación.
- Registro de aprobaciones (usuario y fecha).
- Referencia de contrato y requerimientos de soporte.
- Botón para aprobar el lead y registrar automáticamente el usuario y la fecha de aprobación.
- Seguimiento de cambios (tracking) en todos los campos personalizados.

## Características principales
- Hereda y amplía el modelo `crm.lead`.
- Agrega los campos:
	- Categoria de Lead (`x_lead_category`)
	- Fecha Limite de Procesamiento (`x_delivery_deadline`)
	- Aprobado Por (`x_approved_by`)
	- Fecha de Aprobacion (`x_approved_date`)
	- Duracion desde la aprobacion(dias) (`x_duration_since_approved`)
	- Instalacion Requerida (`x_installation_required`)
	- Fecha de Instalacion (`x_installation_date`)
	- Referencia de Contrato (`x_contract_reference`)
	- Requiere Soporte (`x_support_required`)
- Botón "Aprobar Lead" en la vista de formulario para registrar la aprobación.
- Vista de formulario heredada y mejorada para mostrar todos los campos nuevos en el formulario de registro de leads.
- Datos demo que muestran el uso de todos los campos (solo en modo demo).
- Traducción al español incluida (carpeta `i18n`).

## Instalación
1. Copie la carpeta `crm_test_contact` en su directorio de addons personalizados.
2. Active el modo desarrollador en Odoo.
3. Actualice la lista de aplicaciones y busque "CRM Test Contact".
4. Instale el módulo.

## Uso
- Ingrese al menú de Oportunidades en CRM.
- Al crear o editar una oportunidad, verá los nuevos campos en la pestaña Informacion Adicional.
- Al final se le mostrara tres grupos de Campos Informacion Adcional, Intalacion y Contrato, y Soporte
- Puede categorizar el lead, definir fechas límite, marcar si requiere instalación o soporte, y registrar la aprobación usando el botón "Aprobar Lead".
- El historial de cambios de estos campos se registra en el chatter o chat de odoo.
- Si instala en modo demo, se cargarán ejemplos de oportunidades con todos los campos llenos.

![Vista del formulario](static/description/formulario.png)

## Licencia
LGPL-3
