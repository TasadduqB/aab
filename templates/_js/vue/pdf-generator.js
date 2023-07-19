{% include '_js/vue.js' %}
{% js %}{% raw %}
const { PDFDocument } = PDFLib;
Vue.component('pdf-generator', {
	props: {
		static: Boolean,
		formData: Object,
	},
	data() {
		return {
			stage: 'edit',
			trackedStages: new Set(),
		};
	},
	methods: {
		async makePDF() {
			const pdfDoc = await fetch('/documents/anmeldung-original.pdf')
				.then(res => res.arrayBuffer())
				.then(bytes => PDFDocument.load(bytes));
			const pdfForm = pdfDoc.getForm();

			Object.entries(this.formData).forEach(([fieldName, value]) => {
				pdfForm.getTextField(fieldName).setText(value);
			});

			const blob = new Blob(
				[new Uint8Array(await pdfDoc.save())],
				{type: "application/pdf"}
			);
			const link = document.createElement('a');
			link.href=window.URL.createObjectURL(blob);
			link.download="anmeldung-form-filled.pdf";
			link.click();

			plausible('PDF generator', { props: { stage: 'download' }});
		},
	},
	template: `
		<details class="collapsible" ref="collapsible" :open="static" v-cloak>
			<summary :hidden="static">
				<small>Form helper</small>
				<slot name="header"></slot>
			</summary>
			<template v-if="stage === 'edit'">
				<slot name="form"></slot>
				<hr>
				<div class="buttons no-print">
					<slot name="buttons"></slot>
					<button class="button primary" @click="makePDF">
						Get printable form
					</button>
				</div>
			</template>
		</details>
	`,
});
{% endraw %}{% endjs %}