{% include '_js/vue.js' %}
{% js %}{% raw %}
Vue.component('address-picker', {
	props: ['value'],
	template: `
		<input class="address-autocomplete-input"
			type="text"
			:value="value"
			v-on:input="$emit('input', $event.target.value)">
	`,
});
{% endraw %}{% endjs %}