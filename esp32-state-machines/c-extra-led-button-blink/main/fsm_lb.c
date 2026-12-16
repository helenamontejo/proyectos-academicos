#include "stddef.h"
#include "fsm.h"
#include <stdlib.h>
#include "app_driver.h"

struct lb_fsm_t {
	fsm_t fsm;
	int* boton; // pointer because the ISR and the FSM must access the same copy of the variable
	int gpio; // not a pointer if it is a constant or an internal variable of the FSM
} ;
typedef struct lb_fsm_t lb_fsm_t;

static int comprueba_boton (fsm_t* this) {
	lb_fsm_t* lb_fsm = (lb_fsm_t*) this;
	return *lb_fsm->boton;
}

static void luz_on_and_ack (fsm_t* this) {
	lb_fsm_t* lb_fsm = (lb_fsm_t*) this;
	app_driver_luz_set(lb_fsm->gpio, 1);
	*lb_fsm->boton = 0;
}

static void luz_off_and_ack (fsm_t* this) {
	lb_fsm_t* lb_fsm = (lb_fsm_t*) this;
	app_driver_luz_set(lb_fsm->gpio, 0);
	*lb_fsm->boton = 0;
}

fsm_t*
fsm_new_led_button(int* boton, int gpio)
{
	static fsm_trans_t tt[] = {
		{ 0, comprueba_boton, 1, luz_on_and_ack },
		{ 1, comprueba_boton, 0, luz_off_and_ack },
		{ -1, NULL, -1, NULL }
	};
	lb_fsm_t* lb_fsm = (lb_fsm_t*) malloc (sizeof (lb_fsm_t)); 
	fsm_init ((fsm_t*) lb_fsm, tt); 
	lb_fsm->boton = boton;
	lb_fsm->gpio = gpio;
	return (fsm_t*) lb_fsm;
}

