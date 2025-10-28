import { ComponentFixture, TestBed } from '@angular/core/testing';

import { AlbumElementComponent } from './album-element.component';

describe('AlbumElementComponent', () => {
  let component: AlbumElementComponent;
  let fixture: ComponentFixture<AlbumElementComponent>;

  beforeEach(async () => {
    await TestBed.configureTestingModule({
      imports: [AlbumElementComponent]
    })
    .compileComponents();

    fixture = TestBed.createComponent(AlbumElementComponent);
    component = fixture.componentInstance;
    fixture.detectChanges();
  });

  it('should create', () => {
    expect(component).toBeTruthy();
  });
});
